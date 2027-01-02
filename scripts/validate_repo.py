#!/usr/bin/env python3
"""Deterministic repository integrity validator for token-maxxing-prompts.

Stdlib-only Python 3.10+ checker enforcing:
1. prompt-ids:     unique prompt IDs across prompts/ + archive/ (EN & zh-CN),
                   canonical filenames, and matching H1 heading numbers.
2. mirror-parity:  1:1 EN <-> zh-CN file parity across prompts/, archive/,
                   guides/, plus non-empty / non-raw-copy translation sanity.
3. links:          case-sensitive relative Markdown links, GFM heading anchors
                   (including CJK and duplicate-heading suffixes), and
                   cross-language link guardrails.
4. index-sync:     complete INDEX.md coverage with paired EN & zh-CN links and
                   correct active vs archive placement.
5. readme-sync:    complete README.md and README.zh-CN.md prompt table sync,
                   ID consistency, and #00 / guides coverage.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import html
import os
from pathlib import Path
import posixpath
import re
import sys
from typing import Iterable, Iterator
import unicodedata
from urllib.parse import unquote

ALL_CHECKS = (
    "prompt-ids",
    "mirror-parity",
    "links",
    "index-sync",
    "readme-sync",
)

MIRROR_DIRS = ("prompts", "archive", "guides")
PROMPT_POOLS = (
    ("EN", ("prompts", "archive")),
    ("zh-CN", ("zh-CN/prompts", "zh-CN/archive")),
)

PROMPT_FILENAME_RE = re.compile(
    r"^(?P<num>\d{2,})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)\.md$"
)
ATX_HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})(?:\s+(.*?))?(?:\s+#+\s*)?$")
SETEXT_UNDERLINE_RE = re.compile(r"^\s{0,3}(=+|-+)\s*$")
H1_NUM_RE = re.compile(r"^(?P<num>\d+)\.\s+\S")
FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
REF_LINK_DEF_RE = re.compile(
    r"^\s{0,3}\[([^\]]+)\]:\s*(?:<([^>]+)>|(\S+))(?:\s+.*)?$"
)
TABLE_DELIM_RE = re.compile(r"^\s*\|[\s:\-|]+\|\s*$")
EXTERNAL_URL_RE = re.compile(r"^(?:https?://|mailto:)", re.IGNORECASE)
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
HTML_TAG_RE = re.compile(r"<[^>]+>")
MD_ESCAPE_RE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!~|<>])")


@dataclass(frozen=True)
class Issue:
    check: str
    path: str
    line: int | None
    message: str

    def format(self) -> str:
        loc = f"{self.path}:{self.line}" if self.line is not None else self.path
        return f"{loc}: [{self.check}] {self.message}"


@dataclass(frozen=True)
class MarkdownTable:
    header_line: int
    section_title: str
    headers: tuple[str, ...]
    rows: tuple[tuple[int, tuple[str, ...]], ...]


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass


def iter_non_fence_lines(lines: list[str]) -> Iterator[tuple[int, str]]:
    """Yield (1-based lineno, line) outside CommonMark fenced code blocks."""
    in_fence = False
    fence_char = ""
    fence_len = 0

    for idx, raw in enumerate(lines, 1):
        line = raw.rstrip("\r\n")
        if not in_fence:
            m = FENCE_OPEN_RE.match(line)
            if m:
                marker, info = m.group(1), m.group(2)
                if marker[0] == "`" and "`" in info:
                    yield idx, line
                    continue
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            yield idx, line
        else:
            stripped = line.lstrip(" ")
            indent = len(line) - len(stripped)
            if (
                indent <= 3
                and stripped
                and stripped[0] == fence_char
                and stripped.rstrip(" \t") == fence_char * len(stripped.rstrip(" \t"))
                and len(stripped.rstrip(" \t")) >= fence_len
            ):
                in_fence = False
                fence_char = ""
                fence_len = 0


def mask_inline_code(line: str) -> str:
    """Replace inline code spans with spaces of equal length (CommonMark runs)."""
    out = list(line)
    n = len(line)
    i = 0
    while i < n:
        if line[i] == "\\":
            i += 2
            continue
        if line[i] != "`":
            i += 1
            continue
        j = i
        while j < n and line[j] == "`":
            j += 1
        tick_len = j - i
        # Search for matching exact-length run of backticks.
        k = j
        found = -1
        while k < n:
            if line[k] == "`":
                m = k
                while m < n and line[m] == "`":
                    m += 1
                if m - k == tick_len:
                    found = m
                    break
                k = m
            else:
                k += 1
        if found != -1:
            for pos in range(i, found):
                out[pos] = " "
            i = found
        else:
            i = j
    return "".join(out)


def unwrap_inline_code(text: str) -> str:
    """Unwrap inline code spans to their literal content for heading slugs."""
    out: list[str] = []
    n = len(text)
    i = 0
    while i < n:
        if text[i] != "`":
            out.append(text[i])
            i += 1
            continue
        j = i
        while j < n and text[j] == "`":
            j += 1
        tick_len = j - i
        k = j
        found = -1
        while k < n:
            if text[k] == "`":
                m = k
                while m < n and text[m] == "`":
                    m += 1
                if m - k == tick_len:
                    found = k
                    break
                k = m
            else:
                k += 1
        if found != -1:
            inner = text[j:found]
            if len(inner) >= 2 and inner[0] == " " and inner[-1] == " " and inner.strip(" "):
                inner = inner[1:-1]
            out.append(inner)
            i = found + tick_len
        else:
            out.append(text[i:j])
            i = j
    return "".join(out)


def _parse_link_destination(text: str, pos: int) -> tuple[str | None, int]:
    """Parse `(...)` destination starting at pos right after `(`."""
    n = len(text)
    while pos < n and text[pos] in " \t":
        pos += 1
    if pos >= n:
        return None, pos
    if text[pos] == ")":
        return "", pos + 1

    if text[pos] == "<":
        end = pos + 1
        while end < n and text[end] != ">":
            if text[end] == "\\" and end + 1 < n:
                end += 2
            else:
                end += 1
        if end >= n:
            return None, pos
        dest = text[pos + 1 : end]
        rest = end + 1
    else:
        depth = 0
        end = pos
        while end < n:
            ch = text[end]
            if ch == "\\" and end + 1 < n:
                end += 2
                continue
            if ch in " \t":
                break
            if ch == "(":
                depth += 1
            elif ch == ")":
                if depth == 0:
                    break
                depth -= 1
            end += 1
        dest = text[pos:end]
        rest = end

    while rest < n and text[rest] in " \t":
        rest += 1
    if rest < n and text[rest] in ('"', "'", "("):
        quote = text[rest]
        close = ")" if quote == "(" else quote
        rest += 1
        while rest < n and text[rest] != close:
            if text[rest] == "\\" and rest + 1 < n:
                rest += 2
            else:
                rest += 1
        if rest >= n:
            return None, pos
        rest += 1
        while rest < n and text[rest] in " \t":
            rest += 1

    if rest < n and text[rest] == ")":
        return dest, rest + 1
    return None, pos


def extract_markdown_links(line: str) -> list[tuple[bool, str, str]]:
    """Extract inline Markdown links/images `(is_image, label, dest)` from one line."""
    masked = mask_inline_code(line)
    results: list[tuple[bool, str, str]] = []
    n = len(masked)
    i = 0

    while i < n:
        if masked[i] == "\\":
            i += 2
            continue
        is_image = False
        bracket_start = i
        if masked[i] == "!" and i + 1 < n and masked[i + 1] == "[":
            is_image = True
            bracket_start = i + 1
        elif masked[i] != "[":
            i += 1
            continue

        # Find matching `]`, allowing nested `[...]` (e.g. badges).
        depth = 0
        j = bracket_start
        while j < n:
            if masked[j] == "\\":
                j += 2
                continue
            if masked[j] == "[":
                depth += 1
            elif masked[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1

        if j >= n or depth != 0:
            i += 1
            continue

        if j + 1 < n and masked[j + 1] == "(":
            dest, end_pos = _parse_link_destination(masked, j + 2)
            if dest is not None:
                label = line[bracket_start + 1 : j]
                raw_dest = line[j + 2 : end_pos - 1].strip()
                # Re-parse raw_dest from original `line` to keep any escaped chars intact.
                orig_dest, _ = _parse_link_destination(line, j + 2)
                final_dest = orig_dest if orig_dest is not None else dest
                results.append((is_image, label, final_dest))
                # Also extract nested image link inside badge labels if present.
                if "[" in label and "](" in label:
                    results.extend(extract_markdown_links(label))
                i = end_pos
                continue
        i = bracket_start + 1

    # Reference-style link definition on this line.
    ref_m = REF_LINK_DEF_RE.match(masked)
    if ref_m:
        orig_m = REF_LINK_DEF_RE.match(line)
        if orig_m:
            dest = orig_m.group(2) if orig_m.group(2) is not None else orig_m.group(3)
            results.append((False, orig_m.group(1), dest))

    return results


def strip_markdown_inline(text: str) -> str:
    """Convert heading inline Markdown syntax to visible text for GFM slugging."""
    text = unwrap_inline_code(text)

    # Replace inline images and links with their visible text/alt.
    def _replace_links(s: str) -> str:
        out: list[str] = []
        n = len(s)
        i = 0
        while i < n:
            if s[i] == "\\" and i + 1 < n:
                out.append(s[i : i + 2])
                i += 2
                continue
            start = i + 1 if (s[i] == "!" and i + 1 < n and s[i + 1] == "[") else i
            if s[start] == "[":
                depth = 0
                j = start
                while j < n:
                    if s[j] == "\\":
                        j += 2
                        continue
                    if s[j] == "[":
                        depth += 1
                    elif s[j] == "]":
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                if j < n and depth == 0:
                    inner = _replace_links(s[start + 1 : j])
                    if j + 1 < n and s[j + 1] == "(":
                        dest, end_pos = _parse_link_destination(s, j + 2)
                        if dest is not None:
                            out.append(inner)
                            i = end_pos
                            continue
                    if j + 1 < n and s[j + 1] == "[":
                        k = s.find("]", j + 2)
                        if k != -1:
                            out.append(inner)
                            i = k + 1
                            continue
            out.append(s[i])
            i += 1
        return "".join(out)

    text = _replace_links(text)
    text = HTML_TAG_RE.sub("", text)
    text = html.unescape(text)
    # Remove emphasis markers without destroying literal snake_case underscores.
    text = text.replace("**", "").replace("~~", "")
    text = re.sub(r"(?<!\\)\*", "", text)
    text = re.sub(r"(?<!\w)__+|__+(?!\w)", "", text)
    text = re.sub(r"(?<!\w)_|_(?!\w)", "", text)
    text = MD_ESCAPE_RE.sub(r"\1", text)
    return text


def gfm_slug(heading_text: str) -> str:
    """Compute GitHub Flavored Markdown heading anchor slug."""
    plain = strip_markdown_inline(heading_text).strip().lower()
    out: list[str] = []
    for ch in plain:
        if ch == " ":
            out.append("-")
        elif ch in ("-", "_"):
            out.append(ch)
        elif unicodedata.category(ch)[0] in ("L", "M", "N"):
            out.append(ch)
    return "".join(out)


def extract_headings(lines: list[str]) -> list[tuple[int, int, str, str]]:
    """Return list of (lineno, level, raw_text, unique_gfm_slug) for a file."""
    non_fence = list(iter_non_fence_lines(lines))
    raw_headings: list[tuple[int, int, str]] = []
    i = 0
    while i < len(non_fence):
        lineno, line = non_fence[i]
        m = ATX_HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            text = (m.group(2) or "").strip()
            raw_headings.append((lineno, level, text))
            i += 1
            continue
        # Setext heading check (consecutive physical line with === or ---).
        if (
            i + 1 < len(non_fence)
            and non_fence[i + 1][0] == lineno + 1
            and line.strip()
            and not line.lstrip().startswith((">", "-", "*", "+", "|"))
        ):
            um = SETEXT_UNDERLINE_RE.match(non_fence[i + 1][1])
            if um:
                level = 1 if um.group(1)[0] == "=" else 2
                raw_headings.append((lineno, level, line.strip()))
                i += 2
                continue
        i += 1

    seen: set[str] = set()
    counts: dict[str, int] = {}
    out: list[tuple[int, int, str, str]] = []
    for lineno, level, text in raw_headings:
        base = gfm_slug(text)
        slug = base
        if slug in seen:
            suffix = counts.get(base, 1)
            while f"{base}-{suffix}" in seen:
                suffix += 1
            slug = f"{base}-{suffix}"
            counts[base] = suffix + 1
        else:
            counts[base] = 1
        seen.add(slug)
        out.append((lineno, level, text, slug))
    return out


def split_table_row(line: str) -> tuple[str, ...]:
    """Split a GFM pipe table row into trimmed cells, respecting escapes & inline code."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]

    masked = mask_inline_code(s)
    cells: list[str] = []
    start = 0
    i = 0
    n = len(s)
    while i < n:
        if masked[i] == "\\":
            i += 2
            continue
        if masked[i] == "|":
            cells.append(s[start:i].strip())
            start = i + 1
        i += 1
    cells.append(s[start:].strip())
    return tuple(cells)


def parse_markdown_tables(lines: list[str]) -> list[MarkdownTable]:
    """Parse all GFM pipe tables outside fenced code blocks with section context."""
    non_fence = list(iter_non_fence_lines(lines))
    tables: list[MarkdownTable] = []
    current_section = ""
    i = 0
    n = len(non_fence)

    while i < n:
        lineno, line = non_fence[i]
        hm = ATX_HEADING_RE.match(line)
        if hm:
            current_section = (hm.group(2) or "").strip()
            i += 1
            continue

        if (
            line.lstrip().startswith("|")
            and i + 1 < n
            and non_fence[i + 1][0] == lineno + 1
            and TABLE_DELIM_RE.match(non_fence[i + 1][1])
        ):
            headers = split_table_row(line)
            rows: list[tuple[int, tuple[str, ...]]] = []
            j = i + 2
            prev_ln = non_fence[i + 1][0]
            while j < n and non_fence[j][0] == prev_ln + 1:
                rline = non_fence[j][1]
                if not rline.lstrip().startswith("|"):
                    break
                rows.append((non_fence[j][0], split_table_row(rline)))
                prev_ln = non_fence[j][0]
                j += 1
            tables.append(
                MarkdownTable(
                    header_line=lineno,
                    section_title=current_section,
                    headers=headers,
                    rows=tuple(rows),
                )
            )
            i = j
            continue
        i += 1

    return tables


def index_repo_paths(root: Path) -> tuple[set[str], set[str]]:
    """Walk repo root once (excluding .git) returning exact-case POSIX files & dirs."""
    repo_files: set[str] = set()
    repo_dirs: set[str] = set()

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in (".git", "__pycache__"))
        rel_dir = Path(dirpath).relative_to(root).as_posix()
        if rel_dir != ".":
            repo_dirs.add(rel_dir)
        for fname in sorted(filenames):
            rel_file = fname if rel_dir == "." else f"{rel_dir}/{fname}"
            repo_files.add(rel_file)

    return repo_files, repo_dirs


def read_lines_cache(root: Path, md_files: Iterable[str]) -> dict[str, list[str]]:
    cache: dict[str, list[str]] = {}
    for rel in sorted(md_files):
        text = (root / rel).read_text(encoding="utf-8")
        cache[rel] = text.splitlines()
    return cache


def parse_prompt_filename(filename: str) -> tuple[int, str] | None:
    m = PROMPT_FILENAME_RE.match(filename)
    if not m:
        return None
    num_str = m.group("num")
    pid = int(num_str)
    expected = f"{pid:02d}" if pid < 100 else str(pid)
    if num_str != expected:
        return None
    return pid, num_str


def check_prompt_ids(
    repo_files: set[str],
    repo_dirs: set[str],
    lines_by_file: dict[str, list[str]],
) -> tuple[list[Issue], dict[str, int]]:
    issues: list[Issue] = []
    counts = {"prompts": 0, "archive": 0}

    for pool_name, pool_dirs in PROMPT_POOLS:
        seen_ids: dict[int, list[str]] = {}

        for d in pool_dirs:
            prefix = f"{d}/"
            # Reject unexpected nested subdirectories inside prompt/archive dirs.
            for sub in sorted(repo_dirs):
                if sub.startswith(prefix):
                    issues.append(
                        Issue(
                            "prompt-ids",
                            sub,
                            None,
                            f"unexpected subdirectory inside {d}/",
                        )
                    )

            files_in_dir = sorted(
                f for f in repo_files if f.startswith(prefix) and "/" not in f[len(prefix) :]
            )
            if pool_name == "EN":
                counts[d] = len(files_in_dir)

            for rel in files_in_dir:
                fname = posixpath.basename(rel)
                if not fname.endswith(".md"):
                    issues.append(
                        Issue(
                            "prompt-ids",
                            rel,
                            None,
                            f"non-Markdown file in {d}/",
                        )
                    )
                    continue

                parsed = parse_prompt_filename(fname)
                if parsed is None:
                    issues.append(
                        Issue(
                            "prompt-ids",
                            rel,
                            None,
                            "filename must match NN-kebab-slug.md with canonical zero-padding (00-99, 100+)",
                        )
                    )
                    continue

                pid, _ = parsed
                seen_ids.setdefault(pid, []).append(rel)

                # Verify exactly one ATX H1 whose number matches filename ID.
                headings = extract_headings(lines_by_file[rel])
                h1s = [(ln, text) for ln, lvl, text, _ in headings if lvl == 1]
                if len(h1s) == 0:
                    issues.append(
                        Issue("prompt-ids", rel, 1, "missing top-level '# N. Title' H1 heading")
                    )
                else:
                    if len(h1s) > 1:
                        issues.append(
                            Issue(
                                "prompt-ids",
                                rel,
                                h1s[1][0],
                                f"expected exactly 1 H1 heading, found {len(h1s)}",
                            )
                        )
                    h1_line, h1_text = h1s[0]
                    hm = H1_NUM_RE.match(h1_text)
                    if not hm:
                        issues.append(
                            Issue(
                                "prompt-ids",
                                rel,
                                h1_line,
                                f"H1 heading must start with '{pid}. <Title>', got {h1_text!r}",
                            )
                        )
                    else:
                        h1_num = int(hm.group("num"))
                        if h1_num != pid:
                            issues.append(
                                Issue(
                                    "prompt-ids",
                                    rel,
                                    h1_line,
                                    f"H1 heading number {h1_num} does not match filename ID {pid}",
                                )
                            )

        for pid, paths in sorted(seen_ids.items()):
            if len(paths) > 1:
                joined = ", ".join(paths)
                for p in paths:
                    issues.append(
                        Issue(
                            "prompt-ids",
                            p,
                            None,
                            f"duplicate {pool_name} prompt ID {pid} across prompts/ and archive/: {joined}",
                        )
                    )

    return issues, counts


def _strip_banner_and_blanks(lines: list[str]) -> str:
    body = lines[:]
    if body and body[0].lstrip().startswith(">"):
        body = body[1:]
    return "\n".join(line.strip() for line in body if line.strip())


def check_mirror_parity(
    repo_files: set[str],
    repo_dirs: set[str],
    lines_by_file: dict[str, list[str]],
) -> tuple[list[Issue], dict[str, int]]:
    issues: list[Issue] = []

    en_files: set[str] = set()
    guides_count = 0
    for d in MIRROR_DIRS:
        prefix = f"{d}/"
        for f in repo_files:
            if f.startswith(prefix) and f.endswith(".md"):
                en_files.add(f)
                if d == "guides":
                    guides_count += 1

    zh_files: set[str] = set()
    allowed_zh_prefixes = tuple(f"zh-CN/{d}/" for d in MIRROR_DIRS)
    for f in sorted(repo_files):
        if not f.startswith("zh-CN/"):
            continue
        if not f.startswith(allowed_zh_prefixes) or not f.endswith(".md"):
            issues.append(
                Issue(
                    "mirror-parity",
                    f,
                    None,
                    "stray file under zh-CN/ (only Markdown mirrors under prompts/, archive/, guides/ are allowed)",
                )
            )
            continue
        zh_files.add(f[len("zh-CN/") :])

    allowed_zh_dirs = {"zh-CN", *(f"zh-CN/{d}" for d in MIRROR_DIRS)}
    for d in sorted(repo_dirs):
        if d.startswith("zh-CN/") and d not in allowed_zh_dirs:
            issues.append(
                Issue(
                    "mirror-parity",
                    d,
                    None,
                    "unexpected subdirectory under zh-CN/",
                )
            )

    for rel in sorted(en_files - zh_files):
        issues.append(
            Issue(
                "mirror-parity",
                rel,
                None,
                f"missing zh-CN mirror: zh-CN/{rel}",
            )
        )

    for rel in sorted(zh_files - en_files):
        issues.append(
            Issue(
                "mirror-parity",
                f"zh-CN/{rel}",
                None,
                f"orphan zh-CN file without EN counterpart: {rel}",
            )
        )

    for rel in sorted(en_files & zh_files):
        zh_rel = f"zh-CN/{rel}"
        en_lines = lines_by_file[rel]
        zh_lines = lines_by_file[zh_rel]

        zh_non_ws = "".join(ch for line in zh_lines for ch in line if not ch.isspace())
        if len(zh_non_ws) < 100:
            issues.append(
                Issue(
                    "mirror-parity",
                    zh_rel,
                    None,
                    f"zh-CN mirror appears empty or stub ({len(zh_non_ws)} non-whitespace chars, minimum 100)",
                )
            )
            continue

        en_body = _strip_banner_and_blanks(en_lines)
        zh_body = _strip_banner_and_blanks(zh_lines)
        if en_body == zh_body:
            issues.append(
                Issue(
                    "mirror-parity",
                    zh_rel,
                    None,
                    "zh-CN mirror body is identical to EN source (untranslated copy)",
                )
            )
            continue

        cjk_count = len(CJK_RE.findall(zh_body))
        if cjk_count < 20:
            issues.append(
                Issue(
                    "mirror-parity",
                    zh_rel,
                    None,
                    f"zh-CN mirror body has only {cjk_count} CJK characters (minimum 20; appears untranslated)",
                )
            )

    return issues, {"guides": guides_count, "zh_mirrors": len(zh_files)}


def _is_mirrored_en(rel: str) -> bool:
    return rel.startswith(("prompts/", "archive/", "guides/"))


def _is_mirrored_zh(rel: str) -> bool:
    return rel.startswith(("zh-CN/prompts/", "zh-CN/archive/", "zh-CN/guides/"))


def check_links(
    repo_files: set[str],
    repo_dirs: set[str],
    lines_by_file: dict[str, list[str]],
) -> tuple[list[Issue], int]:
    issues: list[Issue] = []
    anchors_by_file: dict[str, set[str]] = {
        rel: {slug for _, _, _, slug in extract_headings(lines)}
        for rel, lines in lines_by_file.items()
    }
    checked_links = 0

    for src_rel in sorted(lines_by_file):
        src_dir = posixpath.dirname(src_rel)
        for lineno, line in iter_non_fence_lines(lines_by_file[src_rel]):
            for _, _, dest in extract_markdown_links(line):
                raw_dest = dest.strip()
                if EXTERNAL_URL_RE.match(raw_dest):
                    continue
                checked_links += 1

                if not raw_dest:
                    issues.append(Issue("links", src_rel, lineno, "empty Markdown link destination"))
                    continue
                if raw_dest.lower().startswith("file:"):
                    issues.append(
                        Issue("links", src_rel, lineno, f"local file:// link is not portable: {raw_dest}")
                    )
                    continue
                if "\\" in raw_dest:
                    issues.append(
                        Issue("links", src_rel, lineno, f"backslash in relative link (use '/'): {raw_dest}")
                    )
                    continue
                if raw_dest.startswith("/"):
                    issues.append(
                        Issue("links", src_rel, lineno, f"root-relative link is forbidden: {raw_dest}")
                    )
                    continue

                if "#" in raw_dest:
                    path_part, frag_part = raw_dest.split("#", 1)
                else:
                    path_part, frag_part = raw_dest, None

                if frag_part == "":
                    issues.append(
                        Issue("links", src_rel, lineno, f"empty anchor fragment in link: {raw_dest}")
                    )
                    continue

                path_part = unquote(path_part)
                if path_part == "":
                    target_rel = src_rel
                    is_dir_target = False
                else:
                    cleaned = path_part.rstrip("/")
                    joined = posixpath.join(src_dir, cleaned) if src_dir else cleaned
                    target_rel = posixpath.normpath(joined)
                    if target_rel == ".." or target_rel.startswith("../"):
                        issues.append(
                            Issue("links", src_rel, lineno, f"relative link escapes repo root: {raw_dest}")
                        )
                        continue
                    is_dir_target = target_rel == "." or target_rel in repo_dirs

                if is_dir_target:
                    if frag_part is not None:
                        issues.append(
                            Issue(
                                "links",
                                src_rel,
                                lineno,
                                f"heading anchor cannot target a directory: {raw_dest}",
                            )
                        )
                    continue

                if target_rel not in repo_files:
                    issues.append(
                        Issue(
                            "links",
                            src_rel,
                            lineno,
                            f"broken relative link '{raw_dest}' (resolved to '{target_rel}')",
                        )
                    )
                    continue

                if frag_part is not None:
                    if not target_rel.endswith(".md"):
                        issues.append(
                            Issue(
                                "links",
                                src_rel,
                                lineno,
                                f"anchor link targets non-Markdown file '{target_rel}': {raw_dest}",
                            )
                        )
                    else:
                        frag = unquote(frag_part)
                        if frag not in anchors_by_file.get(target_rel, set()):
                            issues.append(
                                Issue(
                                    "links",
                                    src_rel,
                                    lineno,
                                    f"broken heading anchor '#{frag}' in '{target_rel}'",
                                )
                            )

                # Cross-language link guardrails for mirrored content files.
                if _is_mirrored_zh(src_rel):
                    own_en = src_rel[len("zh-CN/") :]
                    if target_rel == "README.md":
                        issues.append(
                            Issue(
                                "links",
                                src_rel,
                                lineno,
                                "zh-CN file links to English README.md instead of README.zh-CN.md",
                            )
                        )
                    elif _is_mirrored_en(target_rel) and target_rel != own_en:
                        issues.append(
                            Issue(
                                "links",
                                src_rel,
                                lineno,
                                f"zh-CN file links to another EN file '{target_rel}' instead of 'zh-CN/{target_rel}'",
                            )
                        )
                elif _is_mirrored_en(src_rel):
                    own_zh = f"zh-CN/{src_rel}"
                    if target_rel == "README.zh-CN.md":
                        issues.append(
                            Issue(
                                "links",
                                src_rel,
                                lineno,
                                "EN file links to README.zh-CN.md instead of README.md",
                            )
                        )
                    elif _is_mirrored_zh(target_rel) and target_rel != own_zh:
                        issues.append(
                            Issue(
                                "links",
                                src_rel,
                                lineno,
                                f"EN file links to another zh-CN file '{target_rel}' instead of its EN mirror",
                            )
                        )

    return issues, checked_links


def _norm_root_link(dest: str) -> tuple[str | None, str | None]:
    raw = dest.strip()
    if "#" in raw:
        return None, f"unexpected anchor fragment in table link: {raw}"
    if EXTERNAL_URL_RE.match(raw) or raw.startswith("/") or "\\" in raw:
        return None, f"table link must be a clean relative POSIX path: {raw}"
    return posixpath.normpath(unquote(raw)), None


def _is_archive_section(section_title: str) -> bool:
    lower = section_title.lower()
    return "archive" in lower or "归档" in section_title


def check_index_sync(
    repo_files: set[str],
    lines_by_file: dict[str, list[str]],
) -> list[Issue]:
    issues: list[Issue] = []
    index_rel = "INDEX.md"
    if index_rel not in lines_by_file:
        return [Issue("index-sync", index_rel, None, "missing INDEX.md")]

    tables = parse_markdown_tables(lines_by_file[index_rel])
    if not tables:
        return [Issue("index-sync", index_rel, None, "no Markdown tables found in INDEX.md")]

    active_repo = {
        f for f in repo_files if f.startswith("prompts/") and "/" not in f[len("prompts/") :] and f.endswith(".md")
    }
    archive_repo = {
        f for f in repo_files if f.startswith("archive/") and "/" not in f[len("archive/") :] and f.endswith(".md")
    }

    has_archive_section = any(_is_archive_section(t.section_title) for t in tables)
    if archive_repo and not has_archive_section:
        issues.append(Issue("index-sync", index_rel, None, "missing Archive section table in INDEX.md"))

    seen_ids: dict[int, int] = {}
    seen_en_paths: dict[str, int] = {}
    indexed_active: set[str] = set()
    indexed_archive: set[str] = set()

    for table in tables:
        if table.headers != ("#", "English", "简体中文"):
            issues.append(
                Issue(
                    "index-sync",
                    index_rel,
                    table.header_line,
                    f"expected table headers ('#', 'English', '简体中文'), got {table.headers}",
                )
            )
            continue

        is_archive = _is_archive_section(table.section_title)
        for lineno, cells in table.rows:
            if len(cells) != 3:
                issues.append(
                    Issue("index-sync", index_rel, lineno, f"expected 3 columns, got {len(cells)}")
                )
                continue

            num_cell, en_cell, zh_cell = cells
            if not re.fullmatch(r"\d{2,}", num_cell):
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"INDEX.md '#' column must be zero-padded digits (e.g. '00'), got {num_cell!r}",
                    )
                )
                continue
            row_id = int(num_cell)
            if row_id in seen_ids:
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"duplicate prompt ID {num_cell} in INDEX.md (first seen at line {seen_ids[row_id]})",
                    )
                )
            else:
                seen_ids[row_id] = lineno

            en_links = extract_markdown_links(en_cell)
            zh_links = extract_markdown_links(zh_cell)
            if len(en_links) != 1:
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"English column must contain exactly 1 link, found {len(en_links)}",
                    )
                )
                continue
            if len(zh_links) != 1:
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"简体中文 column must contain exactly 1 link, found {len(zh_links)}",
                    )
                )
                continue

            en_path, err = _norm_root_link(en_links[0][2])
            if err or en_path is None:
                issues.append(Issue("index-sync", index_rel, lineno, err or "invalid EN link"))
                continue
            zh_path, err = _norm_root_link(zh_links[0][2])
            if err or zh_path is None:
                issues.append(Issue("index-sync", index_rel, lineno, err or "invalid zh-CN link"))
                continue

            expected_prefix = "archive/" if is_archive else "prompts/"
            if not en_path.startswith(expected_prefix):
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"section {table.section_title!r} requires '{expected_prefix}*', got '{en_path}'",
                    )
                )

            parsed = parse_prompt_filename(posixpath.basename(en_path))
            if parsed is None:
                issues.append(
                    Issue("index-sync", index_rel, lineno, f"invalid prompt filename in link: '{en_path}'")
                )
            else:
                file_pid, file_num_str = parsed
                if num_cell != file_num_str or row_id != file_pid:
                    issues.append(
                        Issue(
                            "index-sync",
                            index_rel,
                            lineno,
                            f"row '#' ({num_cell}) does not match linked file '{en_path}'",
                        )
                    )

            expected_zh = f"zh-CN/{en_path}"
            if zh_path != expected_zh:
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"简体中文 link '{zh_path}' does not mirror EN link '{en_path}' (expected '{expected_zh}')",
                    )
                )

            if en_path in seen_en_paths:
                issues.append(
                    Issue(
                        "index-sync",
                        index_rel,
                        lineno,
                        f"duplicate entry for '{en_path}' (first seen at line {seen_en_paths[en_path]})",
                    )
                )
            else:
                seen_en_paths[en_path] = lineno

            if is_archive:
                indexed_archive.add(en_path)
            else:
                indexed_active.add(en_path)

    for missing in sorted(active_repo - indexed_active):
        issues.append(Issue("index-sync", index_rel, None, f"active prompt missing from INDEX.md: {missing}"))
    for extra in sorted(indexed_active - active_repo):
        issues.append(Issue("index-sync", index_rel, None, f"INDEX.md lists non-existent active prompt: {extra}"))
    for missing in sorted(archive_repo - indexed_archive):
        issues.append(Issue("index-sync", index_rel, None, f"archived prompt missing from INDEX.md Archive section: {missing}"))
    for extra in sorted(indexed_archive - archive_repo):
        issues.append(Issue("index-sync", index_rel, None, f"INDEX.md Archive section lists non-existent file: {extra}"))

    return issues


def _collect_all_relative_targets(lines: list[str]) -> set[str]:
    targets: set[str] = set()
    for _, line in iter_non_fence_lines(lines):
        for _, _, dest in extract_markdown_links(line):
            raw = dest.strip()
            if EXTERNAL_URL_RE.match(raw) or not raw or raw.startswith("#"):
                continue
            path_part = raw.split("#", 1)[0]
            if not path_part:
                continue
            targets.add(posixpath.normpath(unquote(path_part).rstrip("/")))
    return targets


def check_readme_sync(
    repo_files: set[str],
    lines_by_file: dict[str, list[str]],
) -> list[Issue]:
    issues: list[Issue] = []

    active_en = {
        f for f in repo_files if f.startswith("prompts/") and "/" not in f[len("prompts/") :] and f.endswith(".md")
    }
    archive_en = {
        f for f in repo_files if f.startswith("archive/") and "/" not in f[len("archive/") :] and f.endswith(".md")
    }
    guides_en = {
        f for f in repo_files if f.startswith("guides/") and "/" not in f[len("guides/") :] and f.endswith(".md")
    }

    zero_prompts = {
        f for f in active_en if (parsed := parse_prompt_filename(posixpath.basename(f))) and parsed[0] == 0
    }
    table_prompts_en = active_en - zero_prompts

    # --- README.md ---
    readme_en = "README.md"
    if readme_en not in lines_by_file:
        issues.append(Issue("readme-sync", readme_en, None, "missing README.md"))
    else:
        en_lines = lines_by_file[readme_en]
        prompt_tables = [
            t for t in parse_markdown_tables(en_lines) if "#" in t.headers and "Prompt" in t.headers
        ]
        if not prompt_tables:
            issues.append(Issue("readme-sync", readme_en, None, "no prompt tables found in README.md"))

        seen_ids: dict[int, int] = {}
        seen_paths: dict[str, int] = {}
        listed_en: set[str] = set()

        for table in prompt_tables:
            num_idx = table.headers.index("#")
            prompt_idx = table.headers.index("Prompt")
            for lineno, cells in table.rows:
                if len(cells) <= max(num_idx, prompt_idx):
                    issues.append(
                        Issue("readme-sync", readme_en, lineno, "table row has fewer cells than header")
                    )
                    continue
                num_cell = cells[num_idx]
                if not re.fullmatch(r"\d+", num_cell):
                    issues.append(
                        Issue("readme-sync", readme_en, lineno, f"invalid '#' cell {num_cell!r}")
                    )
                    continue
                row_id = int(num_cell)
                if row_id in seen_ids:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_en,
                            lineno,
                            f"duplicate prompt ID {row_id} in README.md tables (first seen at line {seen_ids[row_id]})",
                        )
                    )
                else:
                    seen_ids[row_id] = lineno

                links = extract_markdown_links(cells[prompt_idx])
                if len(links) != 1:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_en,
                            lineno,
                            f"Prompt column must contain exactly 1 link, found {len(links)}",
                        )
                    )
                    continue

                en_path, err = _norm_root_link(links[0][2])
                if err or en_path is None:
                    issues.append(Issue("readme-sync", readme_en, lineno, err or "invalid link"))
                    continue

                if not en_path.startswith("prompts/"):
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_en,
                            lineno,
                            f"README.md prompt table must link 'prompts/*.md', got '{en_path}'",
                        )
                    )
                parsed = parse_prompt_filename(posixpath.basename(en_path))
                if parsed is None or parsed[0] != row_id:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_en,
                            lineno,
                            f"row '#' ({row_id}) does not match linked file '{en_path}'",
                        )
                    )

                if en_path in seen_paths:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_en,
                            lineno,
                            f"duplicate table entry for '{en_path}' (first seen at line {seen_paths[en_path]})",
                        )
                    )
                else:
                    seen_paths[en_path] = lineno
                listed_en.add(en_path)

        all_en_targets = _collect_all_relative_targets(en_lines)
        for missing in sorted(table_prompts_en - listed_en):
            issues.append(
                Issue("readme-sync", readme_en, None, f"active prompt missing from README.md tables: {missing}")
            )
        for zp in sorted(zero_prompts):
            if zp not in all_en_targets:
                issues.append(
                    Issue("readme-sync", readme_en, None, f"meta prompt not linked in README.md: {zp}")
                )
        for g in sorted(guides_en):
            if g not in all_en_targets:
                issues.append(
                    Issue("readme-sync", readme_en, None, f"guide not linked in README.md: {g}")
                )

    # --- README.zh-CN.md ---
    readme_zh = "README.zh-CN.md"
    if readme_zh not in lines_by_file:
        issues.append(Issue("readme-sync", readme_zh, None, "missing README.zh-CN.md"))
    else:
        zh_lines = lines_by_file[readme_zh]
        prompt_tables = [
            t for t in parse_markdown_tables(zh_lines) if "#" in t.headers and "Prompt" in t.headers
        ]
        if not prompt_tables:
            issues.append(Issue("readme-sync", readme_zh, None, "no prompt tables found in README.zh-CN.md"))

        has_archive_table = any(_is_archive_section(t.section_title) for t in prompt_tables)
        if archive_en and not has_archive_table:
            issues.append(
                Issue("readme-sync", readme_zh, None, "missing Archive prompt table in README.zh-CN.md")
            )

        seen_ids = {}
        seen_zh_paths: dict[str, int] = {}
        seen_en_paths: dict[str, int] = {}
        listed_active_zh: set[str] = set()
        listed_archive_zh: set[str] = set()

        for table in prompt_tables:
            num_idx = table.headers.index("#")
            prompt_idx = table.headers.index("Prompt")
            is_archive = _is_archive_section(table.section_title)

            for lineno, cells in table.rows:
                if len(cells) <= max(num_idx, prompt_idx):
                    issues.append(
                        Issue("readme-sync", readme_zh, lineno, "table row has fewer cells than header")
                    )
                    continue
                num_cell = cells[num_idx]
                if not re.fullmatch(r"\d+", num_cell):
                    issues.append(
                        Issue("readme-sync", readme_zh, lineno, f"invalid '#' cell {num_cell!r}")
                    )
                    continue
                row_id = int(num_cell)
                if row_id in seen_ids:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"duplicate prompt ID {row_id} in README.zh-CN.md tables (first seen at line {seen_ids[row_id]})",
                        )
                    )
                else:
                    seen_ids[row_id] = lineno

                links = extract_markdown_links(cells[prompt_idx])
                if len(links) != 2:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"Prompt column must contain exactly 2 links (zh-CN + EN), found {len(links)}",
                        )
                    )
                    continue

                zh_path, err1 = _norm_root_link(links[0][2])
                en_path, err2 = _norm_root_link(links[1][2])
                if err1 or zh_path is None:
                    issues.append(Issue("readme-sync", readme_zh, lineno, err1 or "invalid zh-CN link"))
                    continue
                if err2 or en_path is None:
                    issues.append(Issue("readme-sync", readme_zh, lineno, err2 or "invalid EN link"))
                    continue

                expected_en_prefix = "archive/" if is_archive else "prompts/"
                expected_zh_prefix = f"zh-CN/{expected_en_prefix}"
                if not zh_path.startswith(expected_zh_prefix):
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"first Prompt link must start with '{expected_zh_prefix}', got '{zh_path}'",
                        )
                    )
                if not en_path.startswith(expected_en_prefix):
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"second Prompt link must start with '{expected_en_prefix}', got '{en_path}'",
                        )
                    )
                if zh_path != f"zh-CN/{en_path}":
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"zh-CN link '{zh_path}' does not mirror EN link '{en_path}'",
                        )
                    )

                parsed = parse_prompt_filename(posixpath.basename(en_path))
                if parsed is None or parsed[0] != row_id:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"row '#' ({row_id}) does not match linked file '{en_path}'",
                        )
                    )

                if zh_path in seen_zh_paths:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"duplicate zh-CN table entry '{zh_path}' (first seen at line {seen_zh_paths[zh_path]})",
                        )
                    )
                else:
                    seen_zh_paths[zh_path] = lineno

                if en_path in seen_en_paths:
                    issues.append(
                        Issue(
                            "readme-sync",
                            readme_zh,
                            lineno,
                            f"duplicate EN table entry '{en_path}' (first seen at line {seen_en_paths[en_path]})",
                        )
                    )
                else:
                    seen_en_paths[en_path] = lineno

                if is_archive:
                    listed_archive_zh.add(zh_path)
                else:
                    listed_active_zh.add(zh_path)

        all_zh_targets = _collect_all_relative_targets(zh_lines)
        expected_active_zh = {f"zh-CN/{p}" for p in table_prompts_en}
        expected_archive_zh = {f"zh-CN/{p}" for p in archive_en}

        for missing in sorted(expected_active_zh - listed_active_zh):
            issues.append(
                Issue("readme-sync", readme_zh, None, f"active prompt missing from README.zh-CN.md tables: {missing}")
            )
        for missing in sorted(expected_archive_zh - listed_archive_zh):
            issues.append(
                Issue("readme-sync", readme_zh, None, f"archived prompt missing from README.zh-CN.md Archive table: {missing}")
            )
        for zp in sorted(zero_prompts):
            zh_zp = f"zh-CN/{zp}"
            if zh_zp not in all_zh_targets:
                issues.append(
                    Issue("readme-sync", readme_zh, None, f"zh-CN meta prompt not linked in README.zh-CN.md: {zh_zp}")
                )
            if zp not in all_zh_targets:
                issues.append(
                    Issue("readme-sync", readme_zh, None, f"EN meta prompt not linked in README.zh-CN.md: {zp}")
                )
        for g in sorted(guides_en):
            zh_g = f"zh-CN/{g}"
            if zh_g not in all_zh_targets:
                issues.append(
                    Issue("readme-sync", readme_zh, None, f"zh-CN guide not linked in README.zh-CN.md: {zh_g}")
                )
            if g not in all_zh_targets:
                issues.append(
                    Issue("readme-sync", readme_zh, None, f"EN guide not linked in README.zh-CN.md: {g}")
                )

    return issues


def validate_repo(
    root: Path,
    selected_checks: Iterable[str] | None = None,
) -> tuple[list[Issue], dict[str, int]]:
    checks = tuple(selected_checks) if selected_checks else ALL_CHECKS
    repo_files, repo_dirs = index_repo_paths(root)
    md_files = [f for f in repo_files if f.endswith(".md")]
    lines_by_file = read_lines_cache(root, md_files)

    issues: list[Issue] = []
    stats = {
        "prompts": 0,
        "archive": 0,
        "guides": 0,
        "zh_mirrors": 0,
        "links": 0,
        "checks_run": len(checks),
    }

    if "prompt-ids" in checks:
        found, c = check_prompt_ids(repo_files, repo_dirs, lines_by_file)
        issues.extend(found)
        stats["prompts"] = c["prompts"]
        stats["archive"] = c["archive"]

    if "mirror-parity" in checks:
        found, c = check_mirror_parity(repo_files, repo_dirs, lines_by_file)
        issues.extend(found)
        stats["guides"] = c["guides"]
        stats["zh_mirrors"] = c["zh_mirrors"]

    if "links" in checks:
        found, link_count = check_links(repo_files, repo_dirs, lines_by_file)
        issues.extend(found)
        stats["links"] = link_count

    if "index-sync" in checks:
        issues.extend(check_index_sync(repo_files, lines_by_file))

    if "readme-sync" in checks:
        issues.extend(check_readme_sync(repo_files, lines_by_file))

    issues.sort(key=lambda item: (item.path, item.line or 0, item.check, item.message))
    return issues, stats


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Validate token-maxxing-prompts repository integrity."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Repository root to validate (default: parent of scripts/).",
    )
    parser.add_argument(
        "--check",
        dest="checks",
        action="append",
        choices=ALL_CHECKS,
        help="Run only named check(s); repeatable.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Print per-check pass summaries and item counts.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv)
    root = args.root.resolve()
    if not root.exists() or not root.is_dir():
        print(f"ERROR: --root does not exist or is not a directory: {root}", file=sys.stderr)
        return 2

    checks = tuple(dict.fromkeys(args.checks)) if args.checks else ALL_CHECKS
    issues, stats = validate_repo(root, checks)

    if args.verbose:
        counts_by_check = {name: 0 for name in checks}
        for issue in issues:
            counts_by_check[issue.check] = counts_by_check.get(issue.check, 0) + 1
        for name in checks:
            status = "PASS" if counts_by_check[name] == 0 else f"FAIL ({counts_by_check[name]})"
            print(f"  [{name}] {status}")

    if issues:
        for issue in issues:
            print(issue.format(), file=sys.stderr)
        failing_checks = len({issue.check for issue in issues})
        print(
            f"FAILED: {len(issues)} issue(s) found across {failing_checks} check(s).",
            file=sys.stderr,
        )
        return 1

    print(
        f"OK: 0 issues ({stats['prompts']} prompts, {stats['archive']} archived, "
        f"{stats['guides']} guide(s), {stats['zh_mirrors']} zh-CN mirrors, "
        f"{stats['links']} relative/anchor links checked)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
