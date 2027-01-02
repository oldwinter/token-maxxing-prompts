#!/usr/bin/env python3
"""Zero-dependency offline integrity guardrail for token-maxxing-prompts.

Validates:
  1. File encoding & whitespace hygiene (UTF-8, no BOM, LF, EOF newline, trailing ws)
  2. Bilingual EN <-> zh-CN 1-to-1 file parity and naming conventions
  3. Continuous prompt numbering (00..max) and filename <-> H1 consistency
  4. Bidirectional cross-language switch banners on all content files and READMEs
  5. Markdown structure (fences, GFM tables, heading hierarchy, CommonMark emphasis
     flanking around CJK punctuation, and no placeholder 'Source: unknown' strings)
  6. Relative Markdown links (case-exact path check) and GitHub heading anchors
  7. INDEX.md, README.md, and README.zh-CN.md completeness & category-nav sync
  8. Cross-language EN <-> zh-CN content parity (external URL sets, H2/table parity)

Usage:
  python3 scripts/check_repo.py
  python3 scripts/check_repo.py --root /path/to/repo --json
  python3 scripts/check_repo.py --only banners,links
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

CONTENT_DIRS = ("prompts", "archive", "guides")
NUMBERED_DIRS = ("prompts", "archive")
ROOT_DOCS = ("README.md", "README.zh-CN.md", "INDEX.md")

NUMBERED_FILENAME_RE = re.compile(r"^(\d{2})-[a-z0-9-]+\.md$")
H1_NUMBERED_RE = re.compile(r"^#\s+(\d+)\.\s+.+$")
FENCE_RE = re.compile(r"^( {0,3})(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
TABLE_SEP_CELL_RE = re.compile(r"^:?-{1,}:?$")

EN_BANNER_LABELS = frozenset({"简体中文版", "简体中文原版"})
ZH_BANNER_LABELS = frozenset(
    {"English Original", "English Translation", "English Edition"}
)

EN_BANNER_RE = re.compile(
    r"^> 🌐 \[(?P<label>[^\]]+)\]\((?P<target>[^)]+)\) · \[Back to README\]\((?P<home>[^)]+)\)$"
)
ZH_BANNER_RE = re.compile(
    r"^> 🌐 \[(?P<label>[^\]]+)\]\((?P<target>[^)]+)\) · \[返回中文主页\]\((?P<home>[^)]+)\)$"
)

PLACEHOLDER_SOURCE_RE = re.compile(
    r"(?:Source:\s*unknown|出处\s*[:：]?\s*不详)", re.IGNORECASE
)
LOCAL_ABS_PATH_RE = re.compile(
    r"^(?:file://|/Users/|/home/|[A-Za-z]:[/\\]|~/)"
)
HTTP_URL_RE = re.compile(r"https?://[^\s<>)\"']+")
MALFORMED_LINK_SPACE_RE = re.compile(r"\[[^\]]+\]\s+\([^)]+\)")
EMPTY_LINK_RE = re.compile(r"\[\s*\]\(\s*\)")

ALL_CHECKS = (
    "hygiene",
    "parity",
    "numbering",
    "banners",
    "structure",
    "links",
    "indexes",
    "content_parity",
)


@dataclass(frozen=True)
class Violation:
    rule: str
    path: str
    line: int | None
    message: str
    fix: str

    def format(self) -> str:
        loc = f"{self.path}:{self.line}" if self.line is not None else self.path
        return f"[{self.rule}] {loc}: {self.message}\n  Fix: {self.fix}"


def rel_posix(path: Path, root: Path) -> str:
    return path.resolve(strict=False).relative_to(root.resolve(strict=False)).as_posix()


def iter_non_fenced_lines(lines: list[str]) -> Iterable[tuple[int, str]]:
    """Yield (1-indexed line_no, line) outside fenced code blocks."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    for idx, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if m:
            tok = m.group(2)
            rest = m.group(3)
            if not in_fence:
                if tok[0] == "`" and "`" in rest:
                    yield idx, line
                    continue
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
                continue
            if tok[0] == fence_char and len(tok) >= fence_len and rest.strip() == "":
                in_fence = False
                continue
        if not in_fence:
            yield idx, line


def strip_inline_code(text: str) -> str:
    """Replace inline code spans (handling variable-length backtick runs) with spaces."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "`":
            j = i
            while j < n and text[j] == "`":
                j += 1
            tick_len = j - i
            close_idx = -1
            k = j
            while k < n:
                if text[k] == "`":
                    m = k
                    while m < n and text[m] == "`":
                        m += 1
                    if m - k == tick_len:
                        close_idx = m
                        break
                    k = m
                else:
                    k += 1
            if close_idx != -1:
                out.append(" " * (close_idx - i))
                i = close_idx
            else:
                out.append(text[i:j])
                i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def extract_markdown_links(line: str) -> list[tuple[str, str]]:
    """Extract inline Markdown links (text, target) from a single non-fenced line.

    Ignores inline code spans and handles nested brackets in labels and balanced
    parentheses in destinations.
    """
    cleaned = strip_inline_code(line)
    links: list[tuple[str, str]] = []
    i = 0
    n = len(cleaned)
    while i < n:
        if cleaned[i] == "\\" and i + 1 < n:
            i += 2
            continue
        if cleaned[i] == "[":
            # Find matching closing bracket, tracking nested [...]
            depth = 1
            j = i + 1
            while j < n and depth > 0:
                if cleaned[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if cleaned[j] == "[":
                    depth += 1
                elif cleaned[j] == "]":
                    depth -= 1
                j += 1
            if depth == 0 and j < n and cleaned[j] == "(":
                raw_label = line[i + 1 : j - 1]
                k = j + 1
                # Angle-bracketed destination <...>
                if k < n and cleaned[k] == "<":
                    end_angle = cleaned.find(">", k + 1)
                    if end_angle != -1:
                        close_paren = cleaned.find(")", end_angle + 1)
                        if close_paren != -1:
                            target = line[k + 1 : end_angle].strip()
                            links.append((raw_label, target))
                            i = close_paren + 1
                            continue
                pdepth = 1
                while k < n and pdepth > 0:
                    if cleaned[k] == "\\" and k + 1 < n:
                        k += 2
                        continue
                    if cleaned[k] == "(":
                        pdepth += 1
                    elif cleaned[k] == ")":
                        pdepth -= 1
                    k += 1
                if pdepth == 0:
                    raw_dest = line[j + 1 : k - 1].strip()
                    # Strip optional title: url "title" or url 'title'
                    if raw_dest:
                        target = raw_dest.split()[0]
                    else:
                        target = ""
                    links.append((raw_label, target))
                    i = k
                    continue
        i += 1
    return links


def strip_markdown_inline_for_slug(heading_text: str) -> str:
    """Convert inline Markdown in a heading to plain text before GitHub slugging."""
    # Replace links [label](url) with label
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", heading_text)
    # Remove inline backticks, emphasis markers, and HTML tags
    text = text.replace("`", "")
    text = re.sub(r"</?[^>]+>", "", text)
    text = re.sub(r"(\*\*|__|\*|_)", "", text)
    return text


def github_slug(heading_text: str) -> str:
    """Replicate GitHub's heading anchor slug algorithm (github-slugger / GFM)."""
    plain = strip_markdown_inline_for_slug(heading_text).strip().lower()
    out: list[str] = []
    for ch in plain:
        if ch == " ":
            out.append("-")
        elif ch in ("-", "_"):
            out.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat[0] in ("L", "N", "M"):
                out.append(ch)
    return "".join(out)


def collect_heading_slugs(lines: list[str]) -> tuple[set[str], list[tuple[int, int, str, str]]]:
    """Return (slug_set, [(line_no, level, raw_text, slug), ...]) for a file."""
    counts: dict[str, int] = {}
    slugs: set[str] = set()
    headings: list[tuple[int, int, str, str]] = []
    for lineno, line in iter_non_fenced_lines(lines):
        m = HEADING_RE.match(line)
        if not m:
            continue
        level = len(m.group(1))
        raw_text = m.group(2).strip()
        base = github_slug(raw_text)
        seen = counts.get(base, 0)
        slug = base if seen == 0 else f"{base}-{seen}"
        counts[base] = seen + 1
        slugs.add(slug)
        headings.append((lineno, level, raw_text, slug))
    return slugs, headings


def path_exists_case_exact(root: Path, target: Path) -> bool:
    """Verify target exists inside root with exact filename casing (even on macOS APFS)."""
    try:
        rel = target.resolve(strict=False).relative_to(root.resolve(strict=False))
    except ValueError:
        return False
    cur = root.resolve(strict=False)
    for part in rel.parts:
        if not cur.is_dir():
            return False
        try:
            entries = {entry.name for entry in cur.iterdir()}
        except OSError:
            return False
        if part not in entries:
            return False
        cur = cur / part
    return cur.exists()


def collect_repo_markdown_files(root: Path) -> list[Path]:
    """Collect all Markdown content and index/README files tracked in the repo layout."""
    files: list[Path] = []
    for name in ROOT_DOCS:
        p = root / name
        if p.is_file():
            files.append(p)
    for base in (root, root / "zh-CN"):
        for sub in CONTENT_DIRS:
            d = base / sub
            if d.is_dir():
                for p in sorted(d.glob("*.md")):
                    if p.is_file():
                        files.append(p)
    return sorted(set(files))


def check_file_hygiene(root: Path, md_files: list[Path]) -> list[Violation]:
    violations: list[Violation] = []
    for path in md_files:
        rel = rel_posix(path, root)
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            violations.append(
                Violation(
                    rule="hygiene.bom",
                    path=rel,
                    line=1,
                    message="File starts with a UTF-8 BOM (EF BB BF).",
                    fix="Re-save the file as UTF-8 without BOM.",
                )
            )
            raw = raw[3:]
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            violations.append(
                Violation(
                    rule="hygiene.utf8",
                    path=rel,
                    line=None,
                    message=f"File is not valid UTF-8: {exc}.",
                    fix="Convert the file encoding to valid UTF-8.",
                )
            )
            continue
        if "\r" in text:
            first_cr_line = text[: text.index("\r")].count("\n") + 1
            violations.append(
                Violation(
                    rule="hygiene.line-endings",
                    path=rel,
                    line=first_cr_line,
                    message="File contains CR/CRLF line endings.",
                    fix="Normalize line endings to LF (\\n).",
                )
            )
        if not text:
            violations.append(
                Violation(
                    rule="hygiene.empty",
                    path=rel,
                    line=None,
                    message="Markdown file is empty.",
                    fix="Add valid content ending with a single newline.",
                )
            )
            continue
        if not text.endswith("\n") or text.endswith("\n\n"):
            violations.append(
                Violation(
                    rule="hygiene.eof-newline",
                    path=rel,
                    line=text.count("\n") + (0 if text.endswith("\n") else 1),
                    message="File must end with exactly one trailing LF newline.",
                    fix="Ensure the file ends with a single '\\n' character.",
                )
            )
        lines = text.splitlines()
        in_fence = False
        fence_char = ""
        fence_len = 0
        for lineno, line in enumerate(lines, 1):
            m = FENCE_RE.match(line)
            if m:
                tok = m.group(2)
                rest = m.group(3)
                if not in_fence:
                    if not (tok[0] == "`" and "`" in rest):
                        in_fence, fence_char, fence_len = True, tok[0], len(tok)
                elif tok[0] == fence_char and len(tok) >= fence_len and rest.strip() == "":
                    in_fence = False
                continue
            if in_fence:
                continue
            if "\t" in line:
                violations.append(
                    Violation(
                        rule="hygiene.tab",
                        path=rel,
                        line=lineno,
                        message="Tab character found outside fenced code block.",
                        fix="Replace tabs with spaces.",
                    )
                )
            if line.endswith(" "):
                # Allow intentional 2-space CommonMark hard line break inside blockquotes
                is_blockquote_hard_break = (
                    line.lstrip().startswith(">")
                    and line.endswith("  ")
                    and not line.endswith("   ")
                    and lineno < len(lines)
                    and lines[lineno].lstrip().startswith(">")
                )
                if not is_blockquote_hard_break:
                    violations.append(
                        Violation(
                            rule="hygiene.trailing-whitespace",
                            path=rel,
                            line=lineno,
                            message="Trailing whitespace found.",
                            fix="Remove trailing spaces from this line.",
                        )
                    )
    return violations


def check_bilingual_parity(root: Path) -> list[Violation]:
    violations: list[Violation] = []
    for doc in ROOT_DOCS:
        if not (root / doc).is_file():
            violations.append(
                Violation(
                    rule="parity.missing-root-doc",
                    path=doc,
                    line=None,
                    message=f"Required root document '{doc}' is missing.",
                    fix=f"Create '{doc}' and keep it synchronized with the repository.",
                )
            )

    zh_root = root / "zh-CN"
    if not zh_root.is_dir():
        violations.append(
            Violation(
                rule="parity.missing-zh-dir",
                path="zh-CN",
                line=None,
                message="Required Simplified Chinese directory 'zh-CN/' is missing.",
                fix="Create 'zh-CN/' mirroring 'prompts/', 'archive/', and 'guides/'.",
            )
        )
        return violations

    for child in sorted(zh_root.iterdir()):
        if child.is_file():
            violations.append(
                Violation(
                    rule="parity.stray-zh-file",
                    path=rel_posix(child, root),
                    line=None,
                    message="Unexpected top-level file inside 'zh-CN/'.",
                    fix="Move Chinese content under 'zh-CN/prompts/', 'zh-CN/archive/', or 'zh-CN/guides/'.",
                )
            )
        elif child.is_dir() and child.name not in CONTENT_DIRS:
            violations.append(
                Violation(
                    rule="parity.stray-zh-dir",
                    path=rel_posix(child, root),
                    line=None,
                    message=f"Unexpected directory 'zh-CN/{child.name}/' has no English mirror.",
                    fix="Only keep mirrored directories: prompts/, archive/, guides/.",
                )
            )

    for sub in CONTENT_DIRS:
        en_dir = root / sub
        zh_dir = zh_root / sub
        en_files = (
            {p.name for p in en_dir.iterdir() if p.is_file()}
            if en_dir.is_dir()
            else set()
        )
        zh_files = (
            {p.name for p in zh_dir.iterdir() if p.is_file()}
            if zh_dir.is_dir()
            else set()
        )

        for name in sorted(en_files - zh_files):
            violations.append(
                Violation(
                    rule="parity.missing-zh-mirror",
                    path=f"zh-CN/{sub}/{name}",
                    line=None,
                    message=f"English file '{sub}/{name}' has no Simplified Chinese mirror.",
                    fix=f"Create 'zh-CN/{sub}/{name}' mirroring '{sub}/{name}'.",
                )
            )
        for name in sorted(zh_files - en_files):
            violations.append(
                Violation(
                    rule="parity.missing-en-mirror",
                    path=f"{sub}/{name}",
                    line=None,
                    message=f"Chinese file 'zh-CN/{sub}/{name}' has no English mirror.",
                    fix=f"Create '{sub}/{name}' or remove the orphaned 'zh-CN/{sub}/{name}'.",
                )
            )

        if sub in NUMBERED_DIRS:
            for base_prefix, file_set in ((f"{sub}/", en_files), (f"zh-CN/{sub}/", zh_files)):
                for name in sorted(file_set):
                    if not NUMBERED_FILENAME_RE.match(name):
                        violations.append(
                            Violation(
                                rule="parity.filename-format",
                                path=f"{base_prefix}{name}",
                                line=None,
                                message=f"Filename '{name}' does not match 'NN-kebab-case.md'.",
                                fix="Rename to two-digit zero-padded prefix and lowercase ASCII kebab-case (e.g. '08-large-refactor.md').",
                            )
                        )
    return violations


def check_numbering_and_h1(root: Path) -> list[Violation]:
    violations: list[Violation] = []
    for lang_prefix in ("", "zh-CN/"):
        by_num: dict[int, list[str]] = {}
        for sub in NUMBERED_DIRS:
            d = root / f"{lang_prefix}{sub}"
            if not d.is_dir():
                continue
            for p in sorted(d.glob("*.md")):
                rel = rel_posix(p, root)
                m = NUMBERED_FILENAME_RE.match(p.name)
                file_num = int(m.group(1)) if m else None
                if file_num is not None:
                    by_num.setdefault(file_num, []).append(rel)

                lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
                h1s = [
                    (ln, line)
                    for ln, line in iter_non_fenced_lines(lines)
                    if re.match(r"^#\s+", line)
                ]
                if len(h1s) != 1:
                    violations.append(
                        Violation(
                            rule="numbering.h1-count",
                            path=rel,
                            line=h1s[0][0] if h1s else 1,
                            message=f"Expected exactly 1 H1 heading, found {len(h1s)}.",
                            fix="Keep exactly one '# <N>. <Title>' H1 heading at the top of the file.",
                        )
                    )
                    continue
                h1_line, h1_text = h1s[0]
                hm = H1_NUMBERED_RE.match(h1_text)
                if not hm:
                    expected_prefix = f"# {file_num}. " if file_num is not None else "# <N>. "
                    violations.append(
                        Violation(
                            rule="numbering.h1-format",
                            path=rel,
                            line=h1_line,
                            message=f"H1 heading '{h1_text}' does not match '# <N>. <Title>'.",
                            fix=f"Update the H1 heading to start with '{expected_prefix}'.",
                        )
                    )
                elif file_num is not None and int(hm.group(1)) != file_num:
                    violations.append(
                        Violation(
                            rule="numbering.h1-mismatch",
                            path=rel,
                            line=h1_line,
                            message=f"H1 number {hm.group(1)} does not match filename prefix {file_num:02d}.",
                            fix=f"Change H1 prefix to '# {file_num}. ' or rename the file to match.",
                        )
                    )

        # Check guides H1 count
        guide_dir = root / f"{lang_prefix}guides"
        if guide_dir.is_dir():
            for p in sorted(guide_dir.glob("*.md")):
                rel = rel_posix(p, root)
                lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
                h1s = [
                    (ln, line)
                    for ln, line in iter_non_fenced_lines(lines)
                    if re.match(r"^#\s+", line)
                ]
                if len(h1s) != 1:
                    violations.append(
                        Violation(
                            rule="numbering.h1-count",
                            path=rel,
                            line=h1s[0][0] if h1s else 1,
                            message=f"Expected exactly 1 H1 heading in guide, found {len(h1s)}.",
                            fix="Keep exactly one H1 heading in the guide.",
                        )
                    )

        if by_num:
            for num, paths in sorted(by_num.items()):
                if len(paths) > 1:
                    violations.append(
                        Violation(
                            rule="numbering.duplicate",
                            path=paths[0],
                            line=None,
                            message=f"Duplicate prompt number {num:02d} across: {', '.join(paths)}.",
                            fix="Assign a unique prompt number across both prompts/ and archive/.",
                        )
                    )
            max_num = max(by_num)
            missing = [n for n in range(0, max_num + 1) if n not in by_num]
            if missing:
                label = lang_prefix or "en/"
                violations.append(
                    Violation(
                        rule="numbering.gap",
                        path=f"{lang_prefix}prompts",
                        line=None,
                        message=f"Missing prompt number(s) in {label} 00..{max_num:02d}: {[f'{n:02d}' for n in missing]}.",
                        fix="Fill missing prompt numbers or verify no file was accidentally deleted or misnumbered.",
                    )
                )
    return violations


def check_banners(root: Path) -> list[Violation]:
    violations: list[Violation] = []

    readme_en = root / "README.md"
    if readme_en.is_file():
        lines = readme_en.read_text(encoding="utf-8", errors="replace").splitlines()
        first = lines[0] if lines else ""
        if "README.zh-CN.md" not in first or not first.startswith("> 🌐"):
            violations.append(
                Violation(
                    rule="banners.readme-en",
                    path="README.md",
                    line=1,
                    message="README.md line 1 is missing the cross-language switch banner to README.zh-CN.md.",
                    fix="Start README.md with '> 🌐 **Language**: **English** | [简体中文 (README.zh-CN.md)](README.zh-CN.md)  '.",
                )
            )

    readme_zh = root / "README.zh-CN.md"
    if readme_zh.is_file():
        lines = readme_zh.read_text(encoding="utf-8", errors="replace").splitlines()
        first = lines[0] if lines else ""
        if "README.md" not in first or not first.startswith("> 🌐"):
            violations.append(
                Violation(
                    rule="banners.readme-zh",
                    path="README.zh-CN.md",
                    line=1,
                    message="README.zh-CN.md line 1 is missing the cross-language switch banner to README.md.",
                    fix="Start README.zh-CN.md with '> 🌐 **语言 / Language**: [English (README.md)](README.md) | **简体中文**  '.",
                )
            )

    for sub in CONTENT_DIRS:
        en_dir = root / sub
        if en_dir.is_dir():
            for p in sorted(en_dir.glob("*.md")):
                rel = rel_posix(p, root)
                expected_target = f"../zh-CN/{sub}/{p.name}"
                expected_banner = (
                    f"> 🌐 [简体中文版]({expected_target}) · [Back to README](../README.md)"
                )
                lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
                first = lines[0] if lines else ""
                m = EN_BANNER_RE.match(first)
                if not m:
                    violations.append(
                        Violation(
                            rule="banners.en-missing",
                            path=rel,
                            line=1,
                            message="English content file is missing the standard line-1 cross-language banner.",
                            fix=f"Prepend '{expected_banner}' followed by a blank line.",
                        )
                    )
                else:
                    if m.group("label") not in EN_BANNER_LABELS:
                        violations.append(
                            Violation(
                                rule="banners.en-label",
                                path=rel,
                                line=1,
                                message=f"Unexpected EN banner label '{m.group('label')}'.",
                                fix=f"Use one of: {', '.join(sorted(EN_BANNER_LABELS))}.",
                            )
                        )
                    if m.group("target") != expected_target:
                        violations.append(
                            Violation(
                                rule="banners.en-target",
                                path=rel,
                                line=1,
                                message=f"EN banner links to '{m.group('target')}', expected '{expected_target}'.",
                                fix=f"Update the banner target to '({expected_target})'.",
                            )
                        )
                    if m.group("home") != "../README.md":
                        violations.append(
                            Violation(
                                rule="banners.en-home",
                                path=rel,
                                line=1,
                                message=f"EN banner home link is '{m.group('home')}', expected '../README.md'.",
                                fix="Update the home link to '[Back to README](../README.md)'.",
                            )
                        )
                    if len(lines) < 2 or lines[1] != "":
                        violations.append(
                            Violation(
                                rule="banners.blank-line",
                                path=rel,
                                line=2,
                                message="Expected an empty line immediately after the line-1 banner.",
                                fix="Insert a blank line on line 2 before the H1 heading.",
                            )
                        )

        zh_dir = root / "zh-CN" / sub
        if zh_dir.is_dir():
            for p in sorted(zh_dir.glob("*.md")):
                rel = rel_posix(p, root)
                expected_target = f"../../{sub}/{p.name}"
                expected_banner = (
                    f"> 🌐 [English Original]({expected_target}) · [返回中文主页](../../README.zh-CN.md)"
                )
                lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
                first = lines[0] if lines else ""
                m = ZH_BANNER_RE.match(first)
                if not m:
                    violations.append(
                        Violation(
                            rule="banners.zh-missing",
                            path=rel,
                            line=1,
                            message="Simplified Chinese content file is missing the standard line-1 cross-language banner.",
                            fix=f"Prepend '{expected_banner}' followed by a blank line.",
                        )
                    )
                else:
                    if m.group("label") not in ZH_BANNER_LABELS:
                        violations.append(
                            Violation(
                                rule="banners.zh-label",
                                path=rel,
                                line=1,
                                message=f"Unexpected zh-CN banner label '{m.group('label')}'.",
                                fix=f"Use one of: {', '.join(sorted(ZH_BANNER_LABELS))}.",
                            )
                        )
                    if m.group("target") != expected_target:
                        violations.append(
                            Violation(
                                rule="banners.zh-target",
                                path=rel,
                                line=1,
                                message=f"zh-CN banner links to '{m.group('target')}', expected '{expected_target}'.",
                                fix=f"Update the banner target to '({expected_target})'.",
                            )
                        )
                    if m.group("home") != "../../README.zh-CN.md":
                        violations.append(
                            Violation(
                                rule="banners.zh-home",
                                path=rel,
                                line=1,
                                message=f"zh-CN banner home link is '{m.group('home')}', expected '../../README.zh-CN.md'.",
                                fix="Update the home link to '[返回中文主页](../../README.zh-CN.md)'.",
                            )
                        )
                    if len(lines) < 2 or lines[1] != "":
                        violations.append(
                            Violation(
                                rule="banners.blank-line",
                                path=rel,
                                line=2,
                                message="Expected an empty line immediately after the line-1 banner.",
                                fix="Insert a blank line on line 2 before the H1 heading.",
                            )
                        )

        # Cross-check EN <-> zh-CN banner label symmetry when both files exist
        if en_dir.is_dir() and zh_dir.is_dir():
            for en_p in sorted(en_dir.glob("*.md")):
                zh_p = zh_dir / en_p.name
                if not zh_p.is_file():
                    continue
                en_first = en_p.read_text(encoding="utf-8", errors="replace").splitlines()
                zh_first = zh_p.read_text(encoding="utf-8", errors="replace").splitlines()
                em = EN_BANNER_RE.match(en_first[0]) if en_first else None
                zm = ZH_BANNER_RE.match(zh_first[0]) if zh_first else None
                if not (em and zm):
                    continue
                en_lbl = em.group("label")
                zh_lbl = zm.group("label")
                en_is_zh_origin = en_lbl == "简体中文原版"
                zh_is_zh_origin = zh_lbl == "English Translation"
                if en_is_zh_origin != zh_is_zh_origin:
                    violations.append(
                        Violation(
                            rule="banners.label-asymmetry",
                            path=rel_posix(en_p, root),
                            line=1,
                            message=(
                                f"Banner provenance mismatch: EN uses '[{en_lbl}]' while "
                                f"zh-CN uses '[{zh_lbl}]'."
                            ),
                            fix="Pair '[简体中文原版]' with '[English Translation]', and '[简体中文版]' with '[English Original]' or '[English Edition]'.",
                        )
                    )
    return violations


def _is_unicode_ws(ch: str) -> bool:
    return ch == "" or ch.isspace() or unicodedata.category(ch) == "Zs"


def _is_unicode_punct(ch: str) -> bool:
    return bool(ch) and unicodedata.category(ch)[0] in ("P", "S")


def _strip_link_destinations(line: str) -> str:
    """Mask URL destinations inside [text](dest) so '*' inside URLs isn't parsed as emphasis."""
    return re.sub(
        r"\]\(([^)\s]+)\)",
        lambda m: "](" + (" " * len(m.group(1))) + ")",
        line,
    )


def _check_emphasis_block(
    rel: str, block_lines: list[tuple[int, str]]
) -> list[Violation]:
    """Validate CommonMark 0.31.2 flanking delimiter rules for ** and * across a block."""
    violations: list[Violation] = []
    # Build joined text while tracking character offset -> 1-indexed source line number
    joined_parts: list[str] = []
    line_map: list[int] = []
    for idx, (lineno, raw_line) in enumerate(block_lines):
        cleaned = _strip_link_destinations(strip_inline_code(raw_line))
        # Mask leading list bullet marker (* / - / +)
        m_bullet = re.match(r"^(\s*(?:>\s*)*)([*+-])(\s+)", cleaned)
        if m_bullet and m_bullet.group(2) == "*":
            pos = m_bullet.start(2)
            cleaned = cleaned[:pos] + " " + cleaned[pos + 1 :]
        if idx > 0:
            joined_parts.append("\n")
            line_map.append(lineno)
        joined_parts.append(cleaned)
        line_map.extend([lineno] * len(cleaned))

    text = "".join(joined_parts)
    if "*" not in text:
        return violations

    runs: list[tuple[int, int, bool, bool, str, str, int]] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "*" and (i == 0 or text[i - 1] != "\\"):
            j = i
            while j < n and text[j] == "*":
                j += 1
            ln = j - i
            bef = text[i - 1] if i > 0 else ""
            aft = text[j] if j < n else ""
            left = (not _is_unicode_ws(aft)) and (
                (not _is_unicode_punct(aft))
                or _is_unicode_ws(bef)
                or _is_unicode_punct(bef)
            )
            right = (not _is_unicode_ws(bef)) and (
                (not _is_unicode_punct(bef))
                or _is_unicode_ws(aft)
                or _is_unicode_punct(aft)
            )
            runs.append((i, ln, left, right, bef, aft, line_map[i]))
            i = j
        else:
            i += 1

    # 1. Check bold (**) pairs for flanking violations (e.g., CJK + **" or "** + CJK)
    bold_runs = [r for r in runs if r[1] == 2]
    if bold_runs:
        if len(bold_runs) % 2 == 1:
            last = bold_runs[-1]
            violations.append(
                Violation(
                    rule="structure.emphasis-unbalanced",
                    path=rel,
                    line=last[6],
                    message=f"Odd number of '**' delimiters ({len(bold_runs)}) in paragraph.",
                    fix="Close every '**' bold span or escape literal asterisks with '\\*'.",
                )
            )
        else:
            for pair_idx in range(0, len(bold_runs), 2):
                opener = bold_runs[pair_idx]
                closer = bold_runs[pair_idx + 1]
                if not opener[2]:
                    violations.append(
                        Violation(
                            rule="structure.emphasis-flanking",
                            path=rel,
                            line=opener[6],
                            message=(
                                f"Opening '**' fails CommonMark left-flanking rule "
                                f"({opener[4]!r}**{opener[5]!r}) and renders literal '**' on GitHub."
                            ),
                            fix="Move opening CJK punctuation outside '**' (e.g. “**...**”) or insert a space before '**'.",
                        )
                    )
                if not closer[3]:
                    violations.append(
                        Violation(
                            rule="structure.emphasis-flanking",
                            path=rel,
                            line=closer[6],
                            message=(
                                f"Closing '**' fails CommonMark right-flanking rule "
                                f"({closer[4]!r}**{closer[5]!r}) and renders literal '**' or inverted bold on GitHub."
                            ),
                            fix="Move closing CJK punctuation outside '**' (e.g. “**...**”) or insert a space after '**'.",
                        )
                    )

    # 2. Check italic (*) pairs for flanking violations (ignoring numeric footnote 123* and globs *.md)
    italic_runs = [
        r
        for r in runs
        if r[1] == 1
        and not (r[4].isdigit() and (_is_unicode_ws(r[5]) or r[5] in ("|", ",")))
        and not (r[4] == "/" or r[5] == ".")
    ]
    if len(italic_runs) >= 2 and len(italic_runs) % 2 == 0:
        for pair_idx in range(0, len(italic_runs), 2):
            opener = italic_runs[pair_idx]
            closer = italic_runs[pair_idx + 1]
            if not opener[2]:
                violations.append(
                    Violation(
                        rule="structure.emphasis-flanking",
                        path=rel,
                        line=opener[6],
                        message=(
                            f"Opening '*' fails CommonMark left-flanking rule "
                            f"({opener[4]!r}*{opener[5]!r}) and renders literal '*' on GitHub."
                        ),
                        fix="Move opening punctuation outside '*' (e.g. “*...*”) or insert a space before '*'.",
                    )
                )
            if not closer[3]:
                violations.append(
                    Violation(
                        rule="structure.emphasis-flanking",
                        path=rel,
                        line=closer[6],
                        message=(
                            f"Closing '*' fails CommonMark right-flanking rule "
                            f"({closer[4]!r}*{closer[5]!r}) and renders literal '*' on GitHub."
                        ),
                        fix="Move closing punctuation outside '*' (e.g. “*...*”) or insert a space after '*'.",
                    )
                )
    return violations


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith(r"\|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    cur: list[str] = []
    in_code = False
    i = 0
    while i < len(stripped):
        ch = stripped[i]
        if ch == "\\" and i + 1 < len(stripped) and stripped[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
            cur.append(ch)
        elif ch == "|" and not in_code:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def _is_table_separator(line: str) -> bool:
    if "|" not in line:
        return False
    cells = _split_table_row(line)
    return len(cells) >= 2 and all(bool(TABLE_SEP_CELL_RE.match(c)) for c in cells)


def extract_tables(lines: list[str]) -> list[tuple[int, int, int]]:
    """Return [(start_line, num_cols, num_data_rows), ...] for all GFM tables outside fences."""
    non_fenced = dict(iter_non_fenced_lines(lines))
    tables: list[tuple[int, int, int]] = []
    i = 1
    total = len(lines)
    while i <= total:
        if (
            i in non_fenced
            and (i + 1) in non_fenced
            and "|" in non_fenced[i]
            and _is_table_separator(non_fenced[i + 1])
        ):
            cols = len(_split_table_row(non_fenced[i]))
            j = i + 2
            data_rows = 0
            while j <= total and j in non_fenced and non_fenced[j].strip().startswith("|"):
                data_rows += 1
                j += 1
            tables.append((i, cols, data_rows))
            i = j
        else:
            i += 1
    return tables


def check_markdown_structure(root: Path, md_files: list[Path]) -> list[Violation]:
    violations: list[Violation] = []
    for path in md_files:
        rel = rel_posix(path, root)
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()

        # 1. Fenced code block balance
        in_fence = False
        fence_char = ""
        fence_len = 0
        fence_start = 0
        for lineno, line in enumerate(lines, 1):
            m = FENCE_RE.match(line)
            if m:
                tok = m.group(2)
                rest = m.group(3)
                if not in_fence:
                    if tok[0] == "`" and "`" in rest:
                        continue
                    in_fence = True
                    fence_char = tok[0]
                    fence_len = len(tok)
                    fence_start = lineno
                elif tok[0] == fence_char and len(tok) >= fence_len and rest.strip() == "":
                    in_fence = False
        if in_fence:
            violations.append(
                Violation(
                    rule="structure.unclosed-fence",
                    path=rel,
                    line=fence_start,
                    message=f"Fenced code block opened with '{fence_char * fence_len}' is never closed.",
                    fix=f"Add a matching closing '{fence_char * fence_len}' line.",
                )
            )

        # 2. Heading hierarchy check (no level jumps like H1 -> H3)
        prev_level = 0
        for lineno, line in iter_non_fenced_lines(lines):
            hm = HEADING_RE.match(line)
            if hm:
                level = len(hm.group(1))
                if prev_level > 0 and level > prev_level + 1:
                    violations.append(
                        Violation(
                            rule="structure.heading-skip",
                            path=rel,
                            line=lineno,
                            message=f"Heading level jumps from H{prev_level} to H{level}: '{line}'.",
                            fix=f"Change heading level to H{prev_level + 1} ('{'#' * (prev_level + 1)} ...') or add an intermediate H{prev_level + 1} heading.",
                        )
                    )
                prev_level = level

        # 3. Placeholder attribution check
        for lineno, line in iter_non_fenced_lines(lines):
            if PLACEHOLDER_SOURCE_RE.search(line):
                violations.append(
                    Violation(
                        rule="structure.placeholder-source",
                        path=rel,
                        line=lineno,
                        message=f"Placeholder source attribution found: '{line.strip()}'.",
                        fix="Replace 'Source: unknown' / '出处不详' with the verified author and source URL.",
                    )
                )

        # 4. GFM table column consistency
        non_fenced = dict(iter_non_fenced_lines(lines))
        i = 1
        total = len(lines)
        while i <= total:
            if (
                i in non_fenced
                and (i + 1) in non_fenced
                and "|" in non_fenced[i]
                and _is_table_separator(non_fenced[i + 1])
            ):
                header_cols = len(_split_table_row(non_fenced[i]))
                sep_cols = len(_split_table_row(non_fenced[i + 1]))
                if sep_cols != header_cols:
                    violations.append(
                        Violation(
                            rule="structure.table-columns",
                            path=rel,
                            line=i + 1,
                            message=f"Table separator has {sep_cols} columns, header has {header_cols}.",
                            fix=f"Adjust the separator row to have exactly {header_cols} columns.",
                        )
                    )
                j = i + 2
                while j <= total and j in non_fenced and non_fenced[j].strip().startswith("|"):
                    row_cols = len(_split_table_row(non_fenced[j]))
                    if row_cols != header_cols:
                        violations.append(
                            Violation(
                                rule="structure.table-columns",
                                path=rel,
                                line=j,
                                message=f"Table row has {row_cols} columns, expected {header_cols}.",
                                fix=f"Align pipe separators so this row has {header_cols} columns (escape literal pipes as '\\|').",
                            )
                        )
                    j += 1
                i = j
            else:
                i += 1

        # 5. CommonMark flanking delimiter emphasis check (per paragraph/list-item block)
        current_block: list[tuple[int, str]] = []
        last_ln = 0
        for lineno, line in iter_non_fenced_lines(lines):
            stripped = line.strip()
            starts_new_block = (
                stripped == ""
                or lineno != last_ln + 1
                or bool(HEADING_RE.match(line))
                or stripped.startswith("|")
                or stripped == "---"
                or bool(re.match(r"^\s*(?:[-*+]|\d+\.)\s+", line))
            )
            if starts_new_block and current_block:
                violations.extend(_check_emphasis_block(rel, current_block))
                current_block = []
            if stripped != "" and not stripped.startswith("|") and stripped != "---":
                current_block.append((lineno, line))
            last_ln = lineno
        if current_block:
            violations.extend(_check_emphasis_block(rel, current_block))

    return violations


def check_links_and_anchors(root: Path, md_files: list[Path]) -> list[Violation]:
    violations: list[Violation] = []
    slug_cache: dict[Path, set[str]] = {}

    def get_slugs(file_path: Path) -> set[str]:
        resolved = file_path.resolve()
        if resolved not in slug_cache:
            lines = resolved.read_text(encoding="utf-8", errors="replace").splitlines()
            slugs, _ = collect_heading_slugs(lines)
            slug_cache[resolved] = slugs
        return slug_cache[resolved]

    for path in md_files:
        rel = rel_posix(path, root)
        is_zh_content = rel.startswith("zh-CN/")
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()

        for lineno, line in iter_non_fenced_lines(lines):
            cleaned = strip_inline_code(line)
            if MALFORMED_LINK_SPACE_RE.search(cleaned):
                violations.append(
                    Violation(
                        rule="links.malformed-syntax",
                        path=rel,
                        line=lineno,
                        message="Found stray whitespace between ']' and '(' in Markdown link.",
                        fix="Remove whitespace between ']' and '(' so it renders as '[text](target)'.",
                    )
                )
            if EMPTY_LINK_RE.search(cleaned):
                violations.append(
                    Violation(
                        rule="links.empty",
                        path=rel,
                        line=lineno,
                        message="Found empty Markdown link '[]()'.",
                        fix="Provide both link text and destination or remove the empty link.",
                    )
                )

            for label, target in extract_markdown_links(line):
                if not target:
                    violations.append(
                        Violation(
                            rule="links.empty-target",
                            path=rel,
                            line=lineno,
                            message=f"Link '[{label}]()' has an empty target.",
                            fix="Supply a valid relative path, anchor, or https:// URL.",
                        )
                    )
                    continue
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if LOCAL_ABS_PATH_RE.match(target):
                    violations.append(
                        Violation(
                            rule="links.local-path",
                            path=rel,
                            line=lineno,
                            message=f"Link target '{target}' uses a machine-local or file:// path.",
                            fix="Replace with a repository-relative Markdown path.",
                        )
                    )
                    continue

                if "#" in target:
                    path_part, anchor = target.split("#", 1)
                else:
                    path_part, anchor = target, ""

                if path_part == "":
                    target_path = path
                else:
                    target_path = (path.parent / path_part).resolve()
                    if not path_exists_case_exact(root, target_path):
                        violations.append(
                            Violation(
                                rule="links.broken-path",
                                path=rel,
                                line=lineno,
                                message=f"Relative link target '{target}' does not exist (case-exact check).",
                                fix="Fix the relative path or create the missing target file.",
                            )
                        )
                        continue

                if anchor:
                    if target_path.is_dir():
                        violations.append(
                            Violation(
                                rule="links.anchor-on-dir",
                                path=rel,
                                line=lineno,
                                message=f"Anchor '#{anchor}' points to directory '{path_part}'.",
                                fix="Link to a specific Markdown file before '#anchor'.",
                            )
                        )
                    else:
                        valid_slugs = get_slugs(target_path)
                        if anchor not in valid_slugs:
                            violations.append(
                                Violation(
                                    rule="links.broken-anchor",
                                    path=rel,
                                    line=lineno,
                                    message=(
                                        f"Anchor '#{anchor}' not found in "
                                        f"'{rel_posix(target_path, root)}'."
                                    ),
                                    fix=f"Update anchor to match an existing heading slug in '{rel_posix(target_path, root)}'.",
                                )
                            )

                # Enforce that zh-CN body links (line > 1) stay within zh-CN or README.zh-CN/INDEX
                if is_zh_content and lineno > 1 and path_part:
                    target_rel = rel_posix(target_path, root)
                    if target_rel in ("README.md",) or target_rel.startswith(
                        ("prompts/", "archive/", "guides/")
                    ):
                        violations.append(
                            Violation(
                                rule="links.zh-to-en-body",
                                path=rel,
                                line=lineno,
                                message=(
                                    f"zh-CN body link targets English path '{target_rel}' "
                                    f"instead of its zh-CN counterpart."
                                ),
                                fix=f"Link to the Simplified Chinese counterpart ('zh-CN/{target_rel}' or '../../README.zh-CN.md').",
                            )
                        )
    return violations


def _collect_linked_rel_paths(file_path: Path, root: Path) -> tuple[set[str], set[str]]:
    """Return (resolved_file_rel_paths, raw_targets) linked from file_path."""
    rel_paths: set[str] = set()
    raw_targets: set[str] = set()
    lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()
    for _, line in iter_non_fenced_lines(lines):
        for _, target in extract_markdown_links(line):
            raw_targets.add(target)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (file_path.parent / path_part).resolve()
            try:
                rel_paths.add(resolved.relative_to(root.resolve()).as_posix())
            except ValueError:
                pass
    return rel_paths, raw_targets


def check_index_and_readmes(root: Path) -> list[Violation]:
    violations: list[Violation] = []

    en_prompts = (
        sorted(p.name for p in (root / "prompts").glob("*.md"))
        if (root / "prompts").is_dir()
        else []
    )
    en_archive = (
        sorted(p.name for p in (root / "archive").glob("*.md"))
        if (root / "archive").is_dir()
        else []
    )
    expected_en_all = {f"prompts/{n}" for n in en_prompts} | {
        f"archive/{n}" for n in en_archive
    }
    expected_zh_all = {f"zh-CN/{p}" for p in expected_en_all}

    # --- 1. INDEX.md ---
    index_path = root / "INDEX.md"
    index_category_anchors: set[str] = set()
    if index_path.is_file():
        lines = index_path.read_text(encoding="utf-8", errors="replace").splitlines()
        _, headings = collect_heading_slugs(lines)
        h2_by_slug = {
            slug: raw_text for _, lvl, raw_text, slug in headings if lvl == 2
        }
        index_category_anchors = set(h2_by_slug.keys())

        # Check top nav links match their target H2 headings cleanly
        for lineno, line in iter_non_fenced_lines(lines):
            if HEADING_RE.match(line) and line.startswith("## "):
                break
            for label, target in extract_markdown_links(line):
                if target.startswith("#"):
                    slug = target[1:]
                    if slug in h2_by_slug:
                        # Expected label: "<EN> <ZH>" from "## <EN> (<ZH>)"
                        hm = re.match(r"^(.+?)\s*\((.+)\)$", h2_by_slug[slug])
                        if hm:
                            expected_label = f"{hm.group(1).strip()} {hm.group(2).strip()}"
                            if label != expected_label:
                                violations.append(
                                    Violation(
                                        rule="indexes.nav-label-mismatch",
                                        path="INDEX.md",
                                        line=lineno,
                                        message=(
                                            f"Nav link label '[{label}]' does not match target heading "
                                            f"'## {h2_by_slug[slug]}'."
                                        ),
                                        fix=f"Update the nav link text to '[{expected_label}]({target})'.",
                                    )
                                )

        linked_in_index, _ = _collect_linked_rel_paths(index_path, root)
        for req in ("README.md", "README.zh-CN.md", "guides/turn-it-up.md", "zh-CN/guides/turn-it-up.md"):
            if (root / req).is_file() and req not in linked_in_index:
                violations.append(
                    Violation(
                        rule="indexes.missing-header-link",
                        path="INDEX.md",
                        line=None,
                        message=f"INDEX.md is missing a link to '{req}'.",
                        fix=f"Add a link to '{req}' in the INDEX.md header navigation.",
                    )
                )

        # Parse INDEX.md table rows by section
        current_section = ""
        seen_en: dict[str, int] = {}
        seen_zh: dict[str, int] = {}
        for lineno, line in iter_non_fenced_lines(lines):
            hm = HEADING_RE.match(line)
            if hm and len(hm.group(1)) == 2:
                current_section = hm.group(2).strip()
                continue
            if not line.strip().startswith("|") or _is_table_separator(line):
                continue
            cells = _split_table_row(line)
            if len(cells) != 3 or cells[0] == "#":
                continue
            num_cell, en_cell, zh_cell = cells
            en_links = extract_markdown_links(en_cell)
            zh_links = extract_markdown_links(zh_cell)
            if len(en_links) != 1 or len(zh_links) != 1:
                violations.append(
                    Violation(
                        rule="indexes.row-format",
                        path="INDEX.md",
                        line=lineno,
                        message="Each INDEX.md row must contain exactly one EN link and one zh-CN link.",
                        fix="Format row as '| NN | [English title](prompts/...) | [中文标题](zh-CN/prompts/...) |'.",
                    )
                )
                continue
            en_target = en_links[0][1]
            zh_target = zh_links[0][1]
            if zh_target != f"zh-CN/{en_target}":
                violations.append(
                    Violation(
                        rule="indexes.row-pair-mismatch",
                        path="INDEX.md",
                        line=lineno,
                        message=f"EN link '{en_target}' and zh-CN link '{zh_target}' do not point to the same paired file.",
                        fix=f"Set the zh-CN cell link to 'zh-CN/{en_target}'.",
                    )
                )
            m_num = NUMBERED_FILENAME_RE.match(Path(en_target).name)
            if m_num and num_cell != m_num.group(1):
                violations.append(
                    Violation(
                        rule="indexes.row-number-mismatch",
                        path="INDEX.md",
                        line=lineno,
                        message=f"Row number '{num_cell}' does not match filename prefix '{m_num.group(1)}'.",
                        fix=f"Set the '#' column to '{m_num.group(1)}'.",
                    )
                )
            is_archive_section = current_section.lower().startswith("archive")
            if en_target.startswith("archive/") and not is_archive_section:
                violations.append(
                    Violation(
                        rule="indexes.archive-placement",
                        path="INDEX.md",
                        line=lineno,
                        message=f"Archived file '{en_target}' appears under '{current_section}' instead of Archive.",
                        fix="Move this row into '## Archive (归档)'.",
                    )
                )
            elif en_target.startswith("prompts/") and is_archive_section:
                violations.append(
                    Violation(
                        rule="indexes.archive-placement",
                        path="INDEX.md",
                        line=lineno,
                        message=f"Active prompt '{en_target}' appears under Archive section.",
                        fix="Move this row into its active task category section.",
                    )
                )
            if en_target in seen_en:
                violations.append(
                    Violation(
                        rule="indexes.duplicate-row",
                        path="INDEX.md",
                        line=lineno,
                        message=f"Duplicate INDEX.md entry for '{en_target}' (first seen on line {seen_en[en_target]}).",
                        fix="Keep each prompt/archive file in exactly one row of INDEX.md.",
                    )
                )
            seen_en[en_target] = lineno
            seen_zh[zh_target] = lineno

        for missing_en in sorted(expected_en_all - set(seen_en)):
            violations.append(
                Violation(
                    rule="indexes.missing-prompt",
                    path="INDEX.md",
                    line=None,
                    message=f"File '{missing_en}' is missing from INDEX.md.",
                    fix=f"Add a row linking '{missing_en}' and 'zh-CN/{missing_en}' in the matching category table.",
                )
            )
        for missing_zh in sorted(expected_zh_all - set(seen_zh)):
            if missing_zh.removeprefix("zh-CN/") in seen_en:
                violations.append(
                    Violation(
                        rule="indexes.missing-zh-prompt",
                        path="INDEX.md",
                        line=None,
                        message=f"Chinese file '{missing_zh}' is missing from INDEX.md.",
                        fix=f"Link '{missing_zh}' in the zh-CN column of INDEX.md.",
                    )
                )

    # --- 2. README.md ---
    readme_en = root / "README.md"
    if readme_en.is_file():
        linked_en, raw_en = _collect_linked_rel_paths(readme_en, root)
        for req in sorted(expected_en_all):
            if req not in linked_en:
                violations.append(
                    Violation(
                        rule="indexes.readme-en-missing",
                        path="README.md",
                        line=None,
                        message=f"README.md does not link '{req}'.",
                        fix=f"Add a table row or link for '{req}' in README.md.",
                    )
                )
        for req in ("guides/turn-it-up.md", "INDEX.md"):
            if (root / req).is_file() and req not in linked_en:
                violations.append(
                    Violation(
                        rule="indexes.readme-en-missing",
                        path="README.md",
                        line=None,
                        message=f"README.md does not link '{req}'.",
                        fix=f"Add a link to '{req}' in README.md.",
                    )
                )
        for anchor in sorted(index_category_anchors):
            if f"INDEX.md#{anchor}" not in raw_en:
                violations.append(
                    Violation(
                        rule="indexes.readme-en-category-nav",
                        path="README.md",
                        line=None,
                        message=f"README.md category bar is missing 'INDEX.md#{anchor}'.",
                        fix=f"Add a link to 'INDEX.md#{anchor}' in the top category bar of README.md.",
                    )
                )

    # --- 3. README.zh-CN.md ---
    readme_zh = root / "README.zh-CN.md"
    if readme_zh.is_file():
        linked_zh, raw_zh = _collect_linked_rel_paths(readme_zh, root)
        for req in sorted(expected_zh_all):
            if req not in linked_zh:
                violations.append(
                    Violation(
                        rule="indexes.readme-zh-missing",
                        path="README.zh-CN.md",
                        line=None,
                        message=f"README.zh-CN.md does not link '{req}'.",
                        fix=f"Add a table row or link for '{req}' in README.zh-CN.md.",
                    )
                )
        for req in sorted(expected_en_all):
            if req not in linked_zh:
                violations.append(
                    Violation(
                        rule="indexes.readme-zh-missing-en-companion",
                        path="README.zh-CN.md",
                        line=None,
                        message=f"README.zh-CN.md is missing the '[EN]({req})' companion link.",
                        fix=f"Include '（[EN]({req})）' next to the Chinese link in README.zh-CN.md.",
                    )
                )
        for req in ("zh-CN/guides/turn-it-up.md", "guides/turn-it-up.md", "INDEX.md"):
            if (root / req).is_file() and req not in linked_zh:
                violations.append(
                    Violation(
                        rule="indexes.readme-zh-missing",
                        path="README.zh-CN.md",
                        line=None,
                        message=f"README.zh-CN.md does not link '{req}'.",
                        fix=f"Add a link to '{req}' in README.zh-CN.md.",
                    )
                )
        for anchor in sorted(index_category_anchors):
            if f"INDEX.md#{anchor}" not in raw_zh:
                violations.append(
                    Violation(
                        rule="indexes.readme-zh-category-nav",
                        path="README.zh-CN.md",
                        line=None,
                        message=f"README.zh-CN.md category bar is missing 'INDEX.md#{anchor}'.",
                        fix=f"Add a link to 'INDEX.md#{anchor}' in the top category bar of README.zh-CN.md.",
                    )
                )

    return violations


def _extract_external_urls(lines: list[str]) -> set[str]:
    urls: set[str] = set()
    for _, line in iter_non_fenced_lines(lines):
        for _, target in extract_markdown_links(line):
            if target.startswith(("http://", "https://")):
                urls.add(target)
        # Also catch bare external URLs outside code spans
        cleaned = strip_inline_code(line)
        for m in HTTP_URL_RE.finditer(cleaned):
            url = m.group(0).rstrip(".,;:!?])】）》」』")
            urls.add(url)
    return urls


def check_bilingual_content_parity(root: Path) -> list[Violation]:
    violations: list[Violation] = []
    for sub in CONTENT_DIRS:
        en_dir = root / sub
        zh_dir = root / "zh-CN" / sub
        if not (en_dir.is_dir() and zh_dir.is_dir()):
            continue
        for en_path in sorted(en_dir.glob("*.md")):
            zh_path = zh_dir / en_path.name
            if not zh_path.is_file():
                continue
            en_rel = rel_posix(en_path, root)
            zh_rel = rel_posix(zh_path, root)
            en_lines = en_path.read_text(encoding="utf-8", errors="replace").splitlines()
            zh_lines = zh_path.read_text(encoding="utf-8", errors="replace").splitlines()

            # 1. External URL set parity
            en_urls = _extract_external_urls(en_lines)
            zh_urls = _extract_external_urls(zh_lines)
            for url in sorted(en_urls - zh_urls):
                violations.append(
                    Violation(
                        rule="content_parity.missing-url-in-zh",
                        path=zh_rel,
                        line=None,
                        message=f"External URL '{url}' exists in '{en_rel}' but is missing from '{zh_rel}'.",
                        fix=f"Add or fix the URL '{url}' in '{zh_rel}' to match '{en_rel}'.",
                    )
                )
            for url in sorted(zh_urls - en_urls):
                violations.append(
                    Violation(
                        rule="content_parity.missing-url-in-en",
                        path=en_rel,
                        line=None,
                        message=f"External URL '{url}' exists in '{zh_rel}' but is missing from '{en_rel}'.",
                        fix=f"Add or fix the URL '{url}' in '{en_rel}' to match '{zh_rel}'.",
                    )
                )

            # 2. H2 / H3 section heading count parity
            _, en_headings = collect_heading_slugs(en_lines)
            _, zh_headings = collect_heading_slugs(zh_lines)
            for lvl in (2, 3):
                en_cnt = sum(1 for _, h_lvl, _, _ in en_headings if h_lvl == lvl)
                zh_cnt = sum(1 for _, h_lvl, _, _ in zh_headings if h_lvl == lvl)
                if en_cnt != zh_cnt:
                    violations.append(
                        Violation(
                            rule="content_parity.heading-count",
                            path=zh_rel,
                            line=None,
                            message=(
                                f"H{lvl} heading count mismatch: '{en_rel}' has {en_cnt}, "
                                f"'{zh_rel}' has {zh_cnt}."
                            ),
                            fix=f"Align H{lvl} subsection headings between '{en_rel}' and '{zh_rel}'.",
                        )
                    )

            # 3. Markdown table structure parity
            en_tables = [(cols, rows) for _, cols, rows in extract_tables(en_lines)]
            zh_tables = [(cols, rows) for _, cols, rows in extract_tables(zh_lines)]
            if en_tables != zh_tables:
                violations.append(
                    Violation(
                        rule="content_parity.table-shape",
                        path=zh_rel,
                        line=None,
                        message=(
                            f"Table shape mismatch: '{en_rel}' has {en_tables}, "
                            f"'{zh_rel}' has {zh_tables}."
                        ),
                        fix=f"Keep matching table counts, columns, and row counts between '{en_rel}' and '{zh_rel}'.",
                    )
                )
    return violations


def audit_repo(
    root: Path, selected_checks: Iterable[str] | None = None
) -> list[Violation]:
    root = root.resolve()
    checks = set(ALL_CHECKS if selected_checks is None else selected_checks)
    unknown = checks - set(ALL_CHECKS)
    if unknown:
        raise ValueError(f"Unknown check(s): {', '.join(sorted(unknown))}")

    md_files = collect_repo_markdown_files(root)
    violations: list[Violation] = []

    if "hygiene" in checks:
        violations.extend(check_file_hygiene(root, md_files))
    if "parity" in checks:
        violations.extend(check_bilingual_parity(root))
    if "numbering" in checks:
        violations.extend(check_numbering_and_h1(root))
    if "banners" in checks:
        violations.extend(check_banners(root))
    if "structure" in checks:
        violations.extend(check_markdown_structure(root, md_files))
    if "links" in checks:
        violations.extend(check_links_and_anchors(root, md_files))
    if "indexes" in checks:
        violations.extend(check_index_and_readmes(root))
    if "content_parity" in checks:
        violations.extend(check_bilingual_content_parity(root))

    return violations


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Offline bilingual parity, link, index, and Markdown guardrail."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory to audit (defaults to this repo).",
    )
    parser.add_argument(
        "--only",
        type=str,
        default=None,
        help=f"Comma-separated subset of checks to run ({', '.join(ALL_CHECKS)}).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output violations as JSON.",
    )
    args = parser.parse_args(argv)

    selected = (
        [part.strip() for part in args.only.split(",") if part.strip()]
        if args.only
        else None
    )
    root = args.root.resolve()
    violations = audit_repo(root, selected)

    if args.json:
        print(
            json.dumps(
                {
                    "root": os.fspath(root),
                    "ok": len(violations) == 0,
                    "violation_count": len(violations),
                    "violations": [asdict(v) for v in violations],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        if not violations:
            md_count = len(collect_repo_markdown_files(root))
            print(f"OK: {md_count} Markdown files passed all checks (0 violations).")
        else:
            print(f"FAIL: {len(violations)} violation(s) found:\n")
            for v in violations:
                print(v.format())
    return 0 if not violations else 1


if __name__ == "__main__":
    raise SystemExit(main())
