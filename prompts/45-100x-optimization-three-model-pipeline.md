> 🌐 [简体中文原版](../zh-CN/prompts/45-100x-optimization-three-model-pipeline.md) · [Back to README](../README.md)

# 45. 100x optimization: three-model exploration, falsification, and execution pipeline

> Source: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2130126462825243134) (Dec 8, 2026 · 239K views · 1,732 likes · 2,448 bookmarks; originally published in Simplified Chinese). Builds directly on [@poteto's "Be delusional"](28-be-delusional.md).

Operationalize the "100x delusional goal" into a disciplined three-model pipeline: unleash parallel exploration first, force a second model to independently falsify every claim against raw code and production telemetry (never rubber-stamping the first report), and hand only surviving, evidence-backed plans to a coding executor to ship verified PRs.

**Copy-paste (English translation of the Chinese original):**

```
Without adding resources and without sacrificing any functionality, correctness, stability, or maintainability, I want to improve this system's <XX capability> by 100x.

Re-examine the entire system from first principles. You are allowed to question every existing architectural choice, technology selection, and implementation detail—even whether certain pieces of work need to exist at all.

Ground everything in the real codebase and runtime data to locate the true performance ceiling of this system.

Explore thoroughly first and deliver a proposal backed by concrete evidence, quantified upside estimates, and verification methods. Do not modify any code yet.
```

**Three-Model Operational Pipeline**

1. **Stage 1 — Parallel Exploration (`Gemini /swarm`)**: Run the universal prompt above with broad parallel exploration to uncover aggressive, first-principles redesign candidates backed by codebase and runtime evidence.
2. **Stage 2 — Independent Falsification (`Claude`)**: Do **not** let the verifier merely read Stage 1's report and nod along. Require it to inspect the raw source code, runtime metrics, and logs directly to try to disprove each proposal's assumptions, edge cases, and projected gains. Discard anything that fails falsification.
3. **Stage 3 — Implementation & PR Delivery (`Codex`)**: Feed only the proposals that survived falsification into isolated implementation runs, measuring before/after numbers and opening clean, focused PRs. (Khazix merged 9 real performance PRs on [`KKKKhazix/AIHOT`](https://github.com/KKKKhazix/AIHOT) using this exact pipeline.)

**Swap-In Goal Variants**

- Without removing any features, cut the entire codebase in half.
- Without lowering delivery quality, compress the entire development workflow to one-tenth of its current duration.
- Without degrading output quality, cut total business token costs by 90%.
- Assume this product's user base grows 100x in the future—which architectural decisions we made today still hold up?
- Assume AI inference cost drops 100x in the future—which parts of this product's current design are still worth keeping?

**Notes**

- Extends [Prompt 28 (Be delusional)](28-be-delusional.md) from a single-session prompt into a cross-model verification pipeline that separates creative divergence (exploration), adversarial skepticism (falsification), and disciplined execution (PRs).
- Keeping Stage 1 read-only ("Do not modify any code yet") prevents premature edits before Stage 2 kills hallucinated bottlenecks or unsafe shortcuts.
- For single-model benchmark loops and supervised hunting, compare with [Prompt 9 (Benchmark optimization loop)](09-benchmark-optimization-loop.md) and [Prompt 40 (10x Win Hunt)](40-10x-win-hunt.md).

**Origin**

- [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2130126462825243134), Dec 8, 2026 — 239K views, 1,732 likes, 2,448 bookmarks.
- Original Chinese prompt and goal variants preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/45-100x-optimization-three-model-pipeline.md). Reported real-world run: 9 merged performance PRs on [`KKKKhazix/AIHOT`](https://github.com/KKKKhazix/AIHOT).
- Limit: not independently re-benchmarked by this repo. Open a PR with your result.
