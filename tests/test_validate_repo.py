#!/usr/bin/env python3
"""Positive and negative regression tests for scripts/validate_repo.py."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "scripts" / "validate_repo.py"
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_repo as vr  # noqa: E402


def write_text(root: Path, rel: str, content: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def build_valid_fixture(root: Path) -> None:
    """Create a minimal, complete repository fixture that passes every check."""
    write_text(root, "LICENSE", "MIT License\n")

    write_text(
        root,
        "prompts/00-meta-prompt.md",
        "# 0. Meta prompt\n\nLong meta prompt content for testing repository validation.\n",
    )
    write_text(
        root,
        "zh-CN/prompts/00-meta-prompt.md",
        "> 🌐 [English Original](../../prompts/00-meta-prompt.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
        "# 0. 元提示词完整版\n\n"
        "这是用于验证仓库完整性检查器的完整简体中文元提示词说明文档，包含足够的中文内容以通过基本翻译健全性检查，并且确保所有链接均指向正确的双语镜像文件。\n",
    )

    write_text(
        root,
        "prompts/01-parallel-audit.md",
        "# 1. Parallel audit\n\nAudit the repository in parallel. See [Prompt 28](28-be-delusional.md).\n",
    )
    write_text(
        root,
        "zh-CN/prompts/01-parallel-audit.md",
        "> 🌐 [English Original](../../prompts/01-parallel-audit.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
        "# 1. 并行审计\n\n"
        "使用多个独立 subagent 并行只读审查整个代码库，输出按严重度排序的缺陷清单。相关条目见 [Prompt 28](28-be-delusional.md)。\n",
    )

    write_text(
        root,
        "prompts/28-be-delusional.md",
        "# 28. Be delusional\n\nSet an ambitious 100x target and require measured proof before merging.\n",
    )
    write_text(
        root,
        "zh-CN/prompts/28-be-delusional.md",
        "> 🌐 [English Original](../../prompts/28-be-delusional.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
        "# 28. 敢于异想天开\n\n"
        "为重要系统设定远超常规的百倍目标，并强制要求在合并代码之前提供真实可复现的实测证据与基准数据。\n",
    )

    write_text(
        root,
        "prompts/45-three-model-pipeline.md",
        "> 🌐 [简体中文版](../zh-CN/prompts/45-three-model-pipeline.md) · [Back to README](../README.md)\n\n"
        "# 45. Three-model pipeline\n\nBuilds on [Prompt 28](28-be-delusional.md) with exploration and falsification.\n",
    )
    write_text(
        root,
        "zh-CN/prompts/45-three-model-pipeline.md",
        "> 🌐 [English Original](../../prompts/45-three-model-pipeline.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
        "# 45. 三模型优化流水线\n\n"
        "在 [Prompt 28](28-be-delusional.md) 的基础上构建多模型探索、独立证伪与隔离执行流水线，确保每条优化建议都经过源码核验。\n",
    )

    write_text(
        root,
        "archive/13-revenue-leak.md",
        "# 13. Revenue leak\n\nArchived prompt for revenue funnel investigation.\n",
    )
    write_text(
        root,
        "zh-CN/archive/13-revenue-leak.md",
        "> 🌐 [English Original](../../archive/13-revenue-leak.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
        "# 13. 营收漏斗排查\n\n"
        "该归档条目用于系统排查现有流量未能转化为实际营收的流失环节，并优先修复影响最严重的漏斗缺口。\n",
    )

    write_text(
        root,
        "guides/turn-it-up.md",
        "# Turn the settings up\n\nSee [rules](../README.md#rules-for-big-runs).\n",
    )
    write_text(
        root,
        "zh-CN/guides/turn-it-up.md",
        "> 🌐 [English Original](../../guides/turn-it-up.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
        "# 调高设置\n\n"
        "本指南详细说明如何调高模型思考深度、开启并发 subagents 以及合理控制额度消耗。开始前请先阅读[运行规则](../../README.zh-CN.md#运行规则)。\n",
    )

    write_text(
        root,
        "INDEX.md",
        "# Prompts by task\n\n"
        "[Planning 选题与规划](#planning-选题与规划) · [Tests and CI 测试与 CI](#tests-and-ci-测试与-ci) · [Archive 归档](#archive-归档)\n\n"
        "## Planning (选题与规划)\n\n"
        "| # | English | 简体中文 |\n"
        "|---|---------|----------|\n"
        "| 00 | [Meta prompt](prompts/00-meta-prompt.md) | [元提示词](zh-CN/prompts/00-meta-prompt.md) |\n"
        "| 28 | [Be delusional](prompts/28-be-delusional.md) | [敢于异想天开](zh-CN/prompts/28-be-delusional.md) |\n\n"
        "## Tests and CI (测试与 CI)\n\n"
        "| # | English | 简体中文 |\n"
        "|---|---------|----------|\n"
        "| 01 | [Parallel audit](prompts/01-parallel-audit.md) | [并行审计](zh-CN/prompts/01-parallel-audit.md) |\n"
        "| 45 | [Three-model pipeline](prompts/45-three-model-pipeline.md) | [三模型流水线](zh-CN/prompts/45-three-model-pipeline.md) |\n\n"
        "## Archive (归档)\n\n"
        "| # | English | 简体中文 |\n"
        "|---|---------|----------|\n"
        "| 13 | [Revenue leak](archive/13-revenue-leak.md) | [营收漏斗排查](zh-CN/archive/13-revenue-leak.md) |\n",
    )

    write_text(
        root,
        "README.md",
        "# Token Maxxing\n\n"
        "Browse [INDEX](INDEX.md#tests-and-ci-测试与-ci) or the [long meta prompt](prompts/00-meta-prompt.md).\n"
        "Read [the guide](guides/turn-it-up.md).\n\n"
        "## Turn the settings up\n\n"
        "| To do this | Claude Code | Codex |\n"
        "|---|---|---|\n"
        "| Think harder | `/effort xhigh` | Ultra |\n\n"
        "## Ready-made prompts\n\n"
        "| # | Prompt | What you get |\n"
        "|---|--------|--------------|\n"
        "| 1 | [Parallel audit](prompts/01-parallel-audit.md) | Ranked report |\n"
        "| 28 | [Be delusional](prompts/28-be-delusional.md) | Big win |\n\n"
        "## Additional Prompts (This Repo)\n\n"
        "| # | Prompt | Source | What you get |\n"
        "|---|--------|--------|--------------|\n"
        "| 45 | [Three-model pipeline](prompts/45-three-model-pipeline.md) | Builds on [#28](prompts/28-be-delusional.md) | Pipeline |\n\n"
        "## Rules for big runs\n\n"
        "See [archive/](archive/) and [LICENSE](LICENSE).\n",
    )

    write_text(
        root,
        "README.zh-CN.md",
        "# Token Maxxing 中文主页\n\n"
        "查看 [索引](INDEX.md#tests-and-ci-测试与-ci)、[完整版](zh-CN/prompts/00-meta-prompt.md)（[EN](prompts/00-meta-prompt.md)）和[设置指南](zh-CN/guides/turn-it-up.md)（[EN](guides/turn-it-up.md)）。\n\n"
        "## 调高设置\n\n"
        "| 目标 | Claude Code | Codex |\n"
        "|---|---|---|\n"
        "| 更深度思考 | `/effort xhigh` | Ultra |\n\n"
        "## 开箱即用的 Prompts\n\n"
        "| # | Prompt | 你将获得 |\n"
        "|---|--------|----------|\n"
        "| 1 | [并行审计](zh-CN/prompts/01-parallel-audit.md)（[EN](prompts/01-parallel-audit.md)） | 排序报告 |\n"
        "| 28 | [敢于异想天开](zh-CN/prompts/28-be-delusional.md)（[EN](prompts/28-be-delusional.md)） | 大幅改进 |\n\n"
        "## 本仓额外收录 Prompts\n\n"
        "| # | Prompt | 出处 | 你将获得 |\n"
        "|---|--------|------|----------|\n"
        "| 45 | [三模型流水线](zh-CN/prompts/45-three-model-pipeline.md)（[EN](prompts/45-three-model-pipeline.md)） | 承接 [#28](zh-CN/prompts/28-be-delusional.md) | 流水线 |\n\n"
        "## 归档 Prompts (`zh-CN/archive/`)\n\n"
        "| # | Prompt | 说明 |\n"
        "|---|--------|------|\n"
        "| 13 | [营收漏斗排查](zh-CN/archive/13-revenue-leak.md)（[EN](archive/13-revenue-leak.md)） | 排查流失 |\n\n"
        "## 运行规则\n\n"
        "详见 [LICENSE](LICENSE)。\n",
    )


class ValidateRepoTest(unittest.TestCase):
    def make_repo(self) -> Path:
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        build_valid_fixture(root)
        return root

    def run_cli(self, root: Path, *extra_args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT_PATH), "--root", str(root), *extra_args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )

    def test_01_real_repo_passes(self) -> None:
        proc = self.run_cli(REPO_ROOT, "--verbose")
        self.assertEqual(proc.returncode, 0, msg=f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
        self.assertIn("OK: 0 issues", proc.stdout)

    def test_02_clean_fixture_passes(self) -> None:
        root = self.make_repo()
        issues, _ = vr.validate_repo(root)
        self.assertEqual(issues, [])

    def test_03_duplicate_id_across_prompts_and_archive(self) -> None:
        root = self.make_repo()
        write_text(root, "prompts/13-dup.md", "# 13. Duplicate ID\n\nCollides with archive/13.\n")
        write_text(
            root,
            "zh-CN/prompts/13-dup.md",
            "> 🌐 [English Original](../../prompts/13-dup.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
            "# 13. 冲突编号\n\n这是一份刻意制造编号冲突的测试文档，用来验证校验脚本能否准确拦截跨目录重复编号问题。\n",
        )
        issues, _ = vr.validate_repo(root, ("prompt-ids",))
        self.assertTrue(any("duplicate EN prompt ID 13" in i.message for i in issues), issues)
        self.assertTrue(any("duplicate zh-CN prompt ID 13" in i.message for i in issues), issues)

    def test_04_duplicate_id_within_prompts_and_bad_padding(self) -> None:
        root = self.make_repo()
        write_text(root, "prompts/01-second.md", "# 1. Second 01\n\nDuplicate active ID.\n")
        write_text(root, "prompts/005-bad-pad.md", "# 5. Bad pad\n\nNon-canonical padding.\n")
        issues, _ = vr.validate_repo(root, ("prompt-ids",))
        self.assertTrue(any("duplicate EN prompt ID 1" in i.message for i in issues), issues)
        self.assertTrue(any(i.path == "prompts/005-bad-pad.md" for i in issues), issues)

    def test_05_invalid_filename_format(self) -> None:
        root = self.make_repo()
        write_text(root, "prompts/5-unpadded.md", "# 5. Unpadded\n\nBad filename.\n")
        write_text(root, "prompts/70_Upper.md", "# 70. Upper\n\nBad filename.\n")
        issues, _ = vr.validate_repo(root, ("prompt-ids",))
        paths = {i.path for i in issues}
        self.assertIn("prompts/5-unpadded.md", paths)
        self.assertIn("prompts/70_Upper.md", paths)

    def test_06_h1_number_mismatch_missing_and_duplicate(self) -> None:
        root = self.make_repo()
        write_text(root, "prompts/01-parallel-audit.md", "# 2. Wrong number\n\nBody.\n")
        write_text(root, "prompts/28-be-delusional.md", "No heading here.\n")
        write_text(
            root,
            "prompts/45-three-model-pipeline.md",
            "# 45. First H1\n\n# 45. Second H1\n",
        )
        issues, _ = vr.validate_repo(root, ("prompt-ids",))
        self.assertTrue(any(i.path == "prompts/01-parallel-audit.md" and "does not match" in i.message for i in issues), issues)
        self.assertTrue(any(i.path == "prompts/28-be-delusional.md" and "missing" in i.message for i in issues), issues)
        self.assertTrue(any(i.path == "prompts/45-three-model-pipeline.md" and "expected exactly 1 H1" in i.message for i in issues), issues)

    def test_07_missing_zh_cn_mirror_and_orphan_zh_cn(self) -> None:
        root = self.make_repo()
        (root / "zh-CN/prompts/01-parallel-audit.md").unlink()
        (root / "zh-CN/guides/turn-it-up.md").unlink()
        write_text(
            root,
            "zh-CN/prompts/99-orphan.md",
            "# 99. 孤立中文文件\n\n这个文件没有对应的英文原版，应该被镜像一致性检查准确捕获并报错。\n",
        )
        issues, _ = vr.validate_repo(root, ("mirror-parity",))
        msgs = [i.message for i in issues]
        self.assertTrue(any("missing zh-CN mirror: zh-CN/prompts/01-parallel-audit.md" in m for m in msgs), issues)
        self.assertTrue(any("missing zh-CN mirror: zh-CN/guides/turn-it-up.md" in m for m in msgs), issues)
        self.assertTrue(any("orphan zh-CN file" in m for m in msgs), issues)

    def test_08_zh_cn_empty_or_untranslated_copy_rejected(self) -> None:
        root = self.make_repo()
        # (a) empty stub
        write_text(root, "zh-CN/prompts/01-parallel-audit.md", "# 1. 空\n")
        # (b) exact EN copy with a Chinese banner line added
        en_text = (root / "prompts/28-be-delusional.md").read_text(encoding="utf-8")
        write_text(
            root,
            "zh-CN/prompts/28-be-delusional.md",
            "> 🌐 [English Original](../../prompts/28-be-delusional.md) · [返回中文主页](../../README.zh-CN.md)\n\n"
            + en_text
            + "\nExtra English words to exceed 100 chars easily without translating the body.\n",
        )
        # (c) exact identical body to EN
        write_text(
            root,
            "zh-CN/prompts/00-meta-prompt.md",
            (root / "prompts/00-meta-prompt.md").read_text(encoding="utf-8")
            + "\n"
            + "Additional English text making it longer than one hundred characters total.\n",
        )
        issues, _ = vr.validate_repo(root, ("mirror-parity",))
        paths = {i.path for i in issues}
        self.assertIn("zh-CN/prompts/01-parallel-audit.md", paths)
        self.assertIn("zh-CN/prompts/28-be-delusional.md", paths)
        self.assertIn("zh-CN/prompts/00-meta-prompt.md", paths)

    def test_09_broken_relative_file_dir_and_case_mismatch_links(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "prompts/01-parallel-audit.md",
            "# 1. Parallel audit\n\n"
            "[missing](99-missing.md) · [dir](missing-dir/) · [case](28-Be-Delusional.md)\n",
        )
        issues, _ = vr.validate_repo(root, ("links",))
        msgs = [i.message for i in issues]
        self.assertTrue(any("99-missing.md" in m for m in msgs), issues)
        self.assertTrue(any("missing-dir/" in m for m in msgs), issues)
        self.assertTrue(any("28-Be-Delusional.md" in m for m in msgs), issues)

    def test_10_broken_same_file_and_cross_file_anchors(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "prompts/01-parallel-audit.md",
            "# 1. Parallel audit\n\n"
            "[bad1](#nonexistent) · [bad2](../INDEX.md#planning-wrong) · [bad3](../INDEX.md#Planning-选题与规划)\n",
        )
        issues, _ = vr.validate_repo(root, ("links",))
        self.assertEqual(len(issues), 3, issues)

    def test_11_gfm_cjk_percent_encoded_and_duplicate_heading_anchors(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "prompts/01-parallel-audit.md",
            "# 1. Parallel audit\n\n"
            "## Notes\n\nFirst notes.\n\n"
            "## Notes\n\nSecond notes.\n\n"
            "[ok1](#notes) · [ok2](#notes-1) · [ok3](../INDEX.md#tests-and-ci-%E6%B5%8B%E8%AF%95%E4%B8%8E-ci)\n",
        )
        issues, _ = vr.validate_repo(root, ("links",))
        self.assertEqual(issues, [])

        write_text(
            root,
            "prompts/01-parallel-audit.md",
            (root / "prompts/01-parallel-audit.md").read_text(encoding="utf-8") + "[bad](#notes-2)\n",
        )
        issues, _ = vr.validate_repo(root, ("links",))
        self.assertEqual(len(issues), 1, issues)
        self.assertIn("#notes-2", issues[0].message)

    def test_12_code_fences_and_inline_code_ignored(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "prompts/01-parallel-audit.md",
            "# 1. Parallel audit\n\n"
            "Inline `` `[broken](nope.md)` `` and `[also](nope2.md)` are code.\n\n"
            "```markdown\n# 99. Fake heading\n[broken](missing.md)\n```\n\n"
            "~~~\n[broken2](missing2.md)\n~~~\n",
        )
        issues, _ = vr.validate_repo(root, ("prompt-ids", "links"))
        self.assertEqual(issues, [])

    def test_13_zh_cn_cross_language_link_leak_caught(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "zh-CN/prompts/01-parallel-audit.md",
            "> 🌐 [English Original](../../prompts/01-parallel-audit.md) · [Wrong README](../../README.md)\n\n"
            "# 1. 并行审计\n\n"
            "这段中文内容包含足够的字符长度，并故意错误地链接到另一个英文文件 [Prompt 28](../../prompts/28-be-delusional.md)，用来测试跨语言链接护栏。\n",
        )
        issues, _ = vr.validate_repo(root, ("links",))
        msgs = [i.message for i in issues]
        self.assertEqual(len(issues), 2, issues)
        self.assertTrue(any("README.md" in m for m in msgs))
        self.assertTrue(any("prompts/28-be-delusional.md" in m for m in msgs))

    def test_14_index_sync_catches_missing_dup_wrong_section_and_mismatch(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "INDEX.md",
            "# Prompts by task\n\n"
            "## Planning (选题与规划)\n\n"
            "| # | English | 简体中文 |\n"
            "|---|---------|----------|\n"
            "| 00 | [Meta](prompts/00-meta-prompt.md) | [元](zh-CN/prompts/00-meta-prompt.md) |\n"
            "| 00 | [Dup](prompts/28-be-delusional.md) | [错](zh-CN/prompts/01-parallel-audit.md) |\n\n"
            "## Archive (归档)\n\n"
            "| # | English | 简体中文 |\n"
            "|---|---------|----------|\n"
            "| 01 | [Wrong section](prompts/01-parallel-audit.md) | [错区](zh-CN/prompts/01-parallel-audit.md) |\n",
        )
        issues, _ = vr.validate_repo(root, ("index-sync",))
        msgs = "\n".join(i.message for i in issues)
        self.assertIn("duplicate prompt ID 00", msgs)
        self.assertIn("does not mirror EN link", msgs)
        self.assertIn("requires 'archive/*'", msgs)
        self.assertIn("prompts/45-three-model-pipeline.md", msgs)
        self.assertIn("archive/13-revenue-leak.md", msgs)

    def test_15_readme_en_catches_missing_mismatch_and_dup(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "README.md",
            "# Token Maxxing\n\n"
            "## Ready-made prompts\n\n"
            "| # | Prompt | What you get |\n"
            "|---|--------|--------------|\n"
            "| 99 | [Parallel audit](prompts/01-parallel-audit.md) | Mismatch |\n"
            "| 99 | [Dup](prompts/01-parallel-audit.md) | Dup |\n",
        )
        issues, _ = vr.validate_repo(root, ("readme-sync",))
        msgs = "\n".join(i.message for i in issues)
        self.assertIn("does not match linked file", msgs)
        self.assertIn("duplicate prompt ID 99", msgs)
        self.assertIn("prompts/28-be-delusional.md", msgs)
        self.assertIn("prompts/00-meta-prompt.md", msgs)
        self.assertIn("guides/turn-it-up.md", msgs)

    def test_16_readme_zh_catches_missing_en_pair_and_archive(self) -> None:
        root = self.make_repo()
        write_text(
            root,
            "README.zh-CN.md",
            "# Token Maxxing 中文主页\n\n"
            "## 开箱即用的 Prompts\n\n"
            "| # | Prompt | 你将获得 |\n"
            "|---|--------|----------|\n"
            "| 1 | [并行审计](zh-CN/prompts/01-parallel-audit.md) | 缺 EN 链接 |\n"
            "| 28 | [错配](zh-CN/prompts/28-be-delusional.md)（[EN](prompts/45-three-model-pipeline.md)） | 错配 |\n",
        )
        issues, _ = vr.validate_repo(root, ("readme-sync",))
        msgs = "\n".join(i.message for i in issues)
        self.assertIn("exactly 2 links", msgs)
        self.assertIn("does not mirror EN link", msgs)
        self.assertIn("missing Archive prompt table", msgs)
        self.assertIn("zh-CN/archive/13-revenue-leak.md", msgs)

    def test_17_cli_returns_nonzero_on_broken_fixture(self) -> None:
        root = self.make_repo()
        write_text(root, "prompts/13-dup.md", "# 13. Dup\n\n[broken](nope.md)\n")
        proc = self.run_cli(root)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("FAILED:", proc.stderr)
        self.assertIn("[prompt-ids]", proc.stderr)
        self.assertIn("[links]", proc.stderr)


if __name__ == "__main__":
    unittest.main()
