"""Unit tests and mutation checks for scripts/check_repo.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import check_repo  # noqa: E402


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def build_valid_fixture_repo(root: Path) -> None:
    """Create a minimal but complete bilingual repository that passes every check."""
    write_text(
        root / "README.md",
        "> 🌐 **Language**: **English** | [简体中文 (README.zh-CN.md)](README.zh-CN.md)  \n"
        + """\
> 📦 Minimal fixture repo.

# Token Maxxing

**[Browse by task](INDEX.md)** ·
[Planning](INDEX.md#planning-选题与规划) ·
[Archive](INDEX.md#archive-归档)

See [meta prompt](prompts/00-meta-prompt.md) and [guide](guides/turn-it-up.md).

## Ready-made prompts

| # | Prompt | What you get back |
|---|--------|-------------------|
| 1 | [Audit](prompts/01-audit.md) | Ranked report |

## Rules for big and unattended runs

- Write the plan first.

## Archived Prompts (`archive/`)

| # | Prompt | Summary |
|---|--------|---------|
| 2 | [Archived job](archive/02-archived.md) | Niche archived prompt |
""",
    )

    write_text(
        root / "README.zh-CN.md",
        "> 🌐 **语言 / Language**: [English (README.md)](README.md) | **简体中文**  \n"
        + """\
> 📦 最小测试仓库。

# Token Maxxing

**[双语任务索引](INDEX.md)** ·
[选题与规划](INDEX.md#planning-选题与规划) ·
[归档](INDEX.md#archive-归档)

参见 [完整版](zh-CN/prompts/00-meta-prompt.md)（[EN](prompts/00-meta-prompt.md)）和 [指南](zh-CN/guides/turn-it-up.md)（[EN](guides/turn-it-up.md)）。

## 开箱即用的 Prompts

| # | Prompt | 你将获得 |
|---|--------|----------|
| 1 | [审计](zh-CN/prompts/01-audit.md)（[EN](prompts/01-audit.md)） | 排序报告 |

## 大型与无人值守运行规则

- 先写计划。

## 归档 Prompts (`zh-CN/archive/`)

| # | Prompt | 说明 |
|---|--------|------|
| 2 | [归档任务](zh-CN/archive/02-archived.md)（[EN](archive/02-archived.md)） | 小众归档提示词 |
""",
    )

    write_text(
        root / "INDEX.md",
        """\
# Prompts by task · 按任务找 Prompt

[English home](README.md) · [中文主页](README.zh-CN.md) · [Settings guide](guides/turn-it-up.md) · [设置指南](zh-CN/guides/turn-it-up.md)

[Planning 选题与规划](#planning-选题与规划) ·
[Archive 归档](#archive-归档)

## Planning (选题与规划)

| # | English | 简体中文 |
|---|---------|----------|
| 00 | [Meta prompt](prompts/00-meta-prompt.md) | [元提示词](zh-CN/prompts/00-meta-prompt.md) |
| 01 | [Audit](prompts/01-audit.md) | [审计](zh-CN/prompts/01-audit.md) |

## Archive (归档)

| # | English | 简体中文 |
|---|---------|----------|
| 02 | [Archived job](archive/02-archived.md) | [归档任务](zh-CN/archive/02-archived.md) |
""",
    )

    write_text(
        root / "prompts/00-meta-prompt.md",
        """\
> 🌐 [简体中文版](../zh-CN/prompts/00-meta-prompt.md) · [Back to README](../README.md)

# 0. Meta prompt

Reference: [Example](https://example.com/meta).

```
Run meta prompt.
```
""",
    )
    write_text(
        root / "zh-CN/prompts/00-meta-prompt.md",
        """\
> 🌐 [English Original](../../prompts/00-meta-prompt.md) · [返回中文主页](../../README.zh-CN.md)

# 0. 元提示词

出处：[Example](https://example.com/meta)。

```
运行元提示词。
```
""",
    )

    write_text(
        root / "prompts/01-audit.md",
        """\
> 🌐 [简体中文原版](../zh-CN/prompts/01-audit.md) · [Back to README](../README.md)

# 1. Parallel audit

See [meta](00-meta-prompt.md) and [Example](https://example.com/audit).

## Section one

| Col A | Col B |
|---|---|
| 1 | 2 |

```
Audit repo.
```
""",
    )
    write_text(
        root / "zh-CN/prompts/01-audit.md",
        """\
> 🌐 [English Translation](../../prompts/01-audit.md) · [返回中文主页](../../README.zh-CN.md)

# 1. 并行审计

参见 [元提示词](00-meta-prompt.md) 与 [Example](https://example.com/audit)。

## 第一节

| 列 A | 列 B |
|---|---|
| 1 | 2 |

```
审计仓库。
```
""",
    )

    write_text(
        root / "archive/02-archived.md",
        """\
> 🌐 [简体中文版](../zh-CN/archive/02-archived.md) · [Back to README](../README.md)

# 2. Archived job

See [audit](../prompts/01-audit.md).
""",
    )
    write_text(
        root / "zh-CN/archive/02-archived.md",
        """\
> 🌐 [English Original](../../archive/02-archived.md) · [返回中文主页](../../README.zh-CN.md)

# 2. 归档任务

参见 [审计](../prompts/01-audit.md)。
""",
    )

    write_text(
        root / "guides/turn-it-up.md",
        """\
> 🌐 [简体中文版](../zh-CN/guides/turn-it-up.md) · [Back to README](../README.md)

# Turn the settings up

Read the [rules](../README.md#rules-for-big-and-unattended-runs) first.
""",
    )
    write_text(
        root / "zh-CN/guides/turn-it-up.md",
        """\
> 🌐 [English Original](../../guides/turn-it-up.md) · [返回中文主页](../../README.zh-CN.md)

# 调高设置

先阅读[运行规则](../../README.zh-CN.md#大型与无人值守运行规则)。
""",
    )


class TestSlugAndParserHelpers(unittest.TestCase):
    def test_github_slug_bilingual_and_punctuation(self) -> None:
        self.assertEqual(
            check_repo.github_slug("Planning (选题与规划)"),
            "planning-选题与规划",
        )
        self.assertEqual(
            check_repo.github_slug("Tests and CI (测试与 CI)"),
            "tests-and-ci-测试与-ci",
        )
        self.assertEqual(
            check_repo.github_slug("Additional Prompts (This Repo)"),
            "additional-prompts-this-repo",
        )
        self.assertEqual(
            check_repo.github_slug("本仓额外收录 Prompts"),
            "本仓额外收录-prompts",
        )
        self.assertEqual(
            check_repo.github_slug("Agent workflows (Agent 工作流)"),
            "agent-workflows-agent-工作流",
        )

    def test_extract_markdown_links_skips_code_spans(self) -> None:
        line = "Use `[not a link](fake.md)` and [real](prompts/01.md) plus [nested `code`](https://example.com/a(b))."
        links = check_repo.extract_markdown_links(line)
        self.assertEqual(
            links,
            [
                ("real", "prompts/01.md"),
                ("nested `code`", "https://example.com/a(b)"),
            ],
        )


class TestGuardrailRules(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_valid_fixture_repo(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def assert_rules(self, expected_rule: str, checks: list[str] | None = None) -> None:
        violations = check_repo.audit_repo(self.root, checks)
        rules = {v.rule for v in violations}
        self.assertIn(
            expected_rule,
            rules,
            f"Expected rule '{expected_rule}' in {sorted(rules)}; violations={violations}",
        )

    def test_clean_fixture_passes(self) -> None:
        self.assertEqual(check_repo.audit_repo(self.root), [])

    def test_detects_missing_zh_mirror(self) -> None:
        (self.root / "zh-CN/prompts/01-audit.md").unlink()
        self.assert_rules("parity.missing-zh-mirror", ["parity"])

    def test_detects_missing_en_mirror(self) -> None:
        (self.root / "prompts/01-audit.md").unlink()
        self.assert_rules("parity.missing-en-mirror", ["parity"])

    def test_detects_numbering_gap_and_duplicate(self) -> None:
        (self.root / "prompts/01-audit.md").unlink()
        (self.root / "zh-CN/prompts/01-audit.md").unlink()
        self.assert_rules("numbering.gap", ["numbering"])

        write_text(
            self.root / "prompts/02-dup.md",
            "> 🌐 [简体中文版](../zh-CN/prompts/02-dup.md) · [Back to README](../README.md)\n\n# 2. Dup\n",
        )
        self.assert_rules("numbering.duplicate", ["numbering"])

    def test_detects_h1_number_mismatch_and_missing_number(self) -> None:
        write_text(
            self.root / "prompts/01-audit.md",
            "> 🌐 [简体中文原版](../zh-CN/prompts/01-audit.md) · [Back to README](../README.md)\n\n# 99. Wrong number\n",
        )
        self.assert_rules("numbering.h1-mismatch", ["numbering"])

        write_text(
            self.root / "prompts/01-audit.md",
            "> 🌐 [简体中文原版](../zh-CN/prompts/01-audit.md) · [Back to README](../README.md)\n\n# Bonus jobs\n",
        )
        self.assert_rules("numbering.h1-format", ["numbering"])

    def test_detects_missing_banner_and_label_asymmetry(self) -> None:
        write_text(self.root / "prompts/00-meta-prompt.md", "# 0. Meta prompt\n")
        self.assert_rules("banners.en-missing", ["banners"])

        # Restore with wrong provenance label (English Original paired with 简体中文原版)
        write_text(
            self.root / "prompts/00-meta-prompt.md",
            "> 🌐 [简体中文原版](../zh-CN/prompts/00-meta-prompt.md) · [Back to README](../README.md)\n\n# 0. Meta prompt\n",
        )
        self.assert_rules("banners.label-asymmetry", ["banners"])

    def test_detects_broken_link_and_broken_anchor_and_zh_to_en_body_link(self) -> None:
        write_text(
            self.root / "prompts/00-meta-prompt.md",
            "> 🌐 [简体中文版](../zh-CN/prompts/00-meta-prompt.md) · [Back to README](../README.md)\n\n# 0. Meta\n\nSee [missing](99-missing.md).\n",
        )
        self.assert_rules("links.broken-path", ["links"])

        write_text(
            self.root / "guides/turn-it-up.md",
            "> 🌐 [简体中文版](../zh-CN/guides/turn-it-up.md) · [Back to README](../README.md)\n\n# Guide\n\nSee [bad](../README.md#does-not-exist).\n",
        )
        self.assert_rules("links.broken-anchor", ["links"])

        write_text(
            self.root / "zh-CN/archive/02-archived.md",
            "> 🌐 [English Original](../../archive/02-archived.md) · [返回中文主页](../../README.zh-CN.md)\n\n# 2. 归档\n\n错链到英文：[审计](../../prompts/01-audit.md)。\n",
        )
        self.assert_rules("links.zh-to-en-body", ["links"])

    def test_detects_index_nav_mismatch_missing_row_and_pair_mismatch(self) -> None:
        idx = (self.root / "INDEX.md").read_text(encoding="utf-8")
        write_text(
            self.root / "INDEX.md",
            idx.replace("[Planning 选题与规划]", "[Planning 错误标签]"),
        )
        self.assert_rules("indexes.nav-label-mismatch", ["indexes"])

        write_text(
            self.root / "INDEX.md",
            idx.replace("zh-CN/prompts/01-audit.md", "zh-CN/prompts/00-meta-prompt.md"),
        )
        self.assert_rules("indexes.row-pair-mismatch", ["indexes"])

        write_text(
            self.root / "INDEX.md",
            "\n".join(line for line in idx.splitlines() if "01-audit.md" not in line) + "\n",
        )
        self.assert_rules("indexes.missing-prompt", ["indexes"])

    def test_detects_readme_missing_archive_link(self) -> None:
        readme = (self.root / "README.md").read_text(encoding="utf-8")
        write_text(
            self.root / "README.md",
            "\n".join(line for line in readme.splitlines() if "02-archived.md" not in line) + "\n",
        )
        self.assert_rules("indexes.readme-en-missing", ["indexes"])

    def test_detects_cjk_emphasis_flanking_and_heading_skip_and_placeholder_source(self) -> None:
        write_text(
            self.root / "zh-CN/prompts/00-meta-prompt.md",
            (
                "> 🌐 [English Original](../../prompts/00-meta-prompt.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
                "# 0. 元提示词\n\n"
                "加上**“拿实测说话”**极其管用。\n\n"
                "### 跳级标题\n\n"
                "- 出处不详\n"
            ),
        )
        violations = check_repo.audit_repo(self.root, ["structure"])
        rules = {v.rule for v in violations}
        self.assertIn("structure.emphasis-flanking", rules)
        self.assertIn("structure.heading-skip", rules)
        self.assertIn("structure.placeholder-source", rules)

    def test_detects_unclosed_fence_and_bad_table_columns(self) -> None:
        write_text(
            self.root / "prompts/01-audit.md",
            (
                "> 🌐 [简体中文原版](../zh-CN/prompts/01-audit.md) · [Back to README](../README.md)\n\n"
                "# 1. Audit\n\n"
                "| A | B |\n"
                "|---|---|\n"
                "| only one |\n\n"
                "```\nunclosed fence\n"
            ),
        )
        violations = check_repo.audit_repo(self.root, ["structure"])
        rules = {v.rule for v in violations}
        self.assertIn("structure.table-columns", rules)
        self.assertIn("structure.unclosed-fence", rules)

    def test_detects_external_url_and_heading_and_table_parity_drift(self) -> None:
        write_text(
            self.root / "zh-CN/prompts/01-audit.md",
            (
                "> 🌐 [English Translation](../../prompts/01-audit.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
                "# 1. 并行审计\n\n"
                "参见 [元提示词](00-meta-prompt.md)。\n"
            ),
        )
        violations = check_repo.audit_repo(self.root, ["content_parity"])
        rules = {v.rule for v in violations}
        self.assertIn("content_parity.missing-url-in-zh", rules)
        self.assertIn("content_parity.heading-count", rules)
        self.assertIn("content_parity.table-shape", rules)

    def test_detects_hygiene_bom_crlf_and_trailing_whitespace(self) -> None:
        (self.root / "prompts/00-meta-prompt.md").write_bytes(
            b"\xef\xbb\xbf> \xf0\x9f\x8c\x90 [a](../zh-CN/prompts/00-meta-prompt.md)\r\n\r\n# 0. Meta  \r\n"
        )
        violations = check_repo.audit_repo(self.root, ["hygiene"])
        rules = {v.rule for v in violations}
        self.assertIn("hygiene.bom", rules)
        self.assertIn("hygiene.line-endings", rules)
        self.assertIn("hygiene.trailing-whitespace", rules)

    def test_cli_json_and_exit_codes(self) -> None:
        ok_proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts/check_repo.py"), "--root", str(self.root), "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(ok_proc.returncode, 0, ok_proc.stderr)
        ok_payload = json.loads(ok_proc.stdout)
        self.assertTrue(ok_payload["ok"])
        self.assertEqual(ok_payload["violation_count"], 0)

        (self.root / "zh-CN/prompts/01-audit.md").unlink()
        fail_proc = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts/check_repo.py"),
                "--root",
                str(self.root),
                "--only",
                "parity",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(fail_proc.returncode, 1)
        fail_payload = json.loads(fail_proc.stdout)
        self.assertFalse(fail_payload["ok"])
        self.assertEqual(fail_payload["violations"][0]["rule"], "parity.missing-zh-mirror")


class TestLiveRepositoryIntegrity(unittest.TestCase):
    def test_live_repo_passes_all_guardrails(self) -> None:
        violations = check_repo.audit_repo(REPO_ROOT)
        formatted = "\n".join(v.format() for v in violations)
        self.assertEqual(violations, [], f"Live repository has guardrail violations:\n{formatted}")


if __name__ == "__main__":
    unittest.main()
