> 🌐 [简体中文版](../zh-CN/prompts/42-slop-audit.md) · [Back to README](../README.md)

# 42. Deep codebase slop audit (SLOP AUDIT)

> Source: [@theo on X](https://x.com/theo/status/2136193762397438207), from his [thread of prompts](https://x.com/theo/status/2136193752117252340) (Dec 25, 2026).

Run an exhaustive, read-only, subagent-powered audit of LLM-generated junk across every source and test file—backed by a web-researched slop catalog, an adversarial second agent defending each finding, and strict line-level deduplication.

**Copy-paste:**

```
I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.
2. Read every source and test file in full against that catalog. No sampling.
3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.
4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.
```

**Notes**

- Strictly read-only on the first pass: you get a complete, deduplicated inventory of slop categories, line counts, risk tiers, and incidental real bugs before a single line is removed.
- Distinct from [Prompt 30](30-delete-first.md) (which immediately deletes unused code on a branch and only borrowed Step 3's second-agent check) and [Prompt 4](04-code-archaeology.md) (which maps neglected legacy modules rather than auditing every file against an LLM-slop catalog).
- Once you review and approve the report, you can follow up with targeted cleanup PRs or pair with [Prompt 34](34-delete-useless-tests.md) for the test suite.

**Origin**

- [@theo on X](https://x.com/theo/status/2136193762397438207), Dec 25, 2026 — lead-in: *"Kill slop in your codebase:"* ([thread](https://x.com/theo/status/2136193752117252340)).
- Verbatim prompt from Theo's thread (added in this repo).
- Limit: not yet run and measured by this repo. Open a PR with your result.
