> 🌐 [简体中文原版](../zh-CN/prompts/48-multi-model-distill-and-rewrite.md) · [Back to README](../README.md)

# 48. 12-step multi-model distill-and-rewrite workflow

> Source: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2104833264661987610) (Sep 29, 2026 · 222K views · 987 bookmarks; companion rewrite workflow post: 710K views · 3,000 bookmarks; open-source repo [`KKKKhazix/AIHOT`](https://github.com/KKKKhazix/AIHOT); originally published in Simplified Chinese).

Core thesis: *"A potentially far more efficient path than refactoring a legacy mess: distill the source repository directly into a complete functional specification and handoff package, then rewrite it cleanly from scratch using frontier models—without looking at the old code."* Verified in production through parallel cross-model audits and a 6-hour shadow-deployment rehearsal.

**Reusable Copy-Paste Prompt Template (swap in your current top models):**

```
We are executing a clean-room distill-and-rewrite of <legacy-repo> into <target-repo> instead of incrementally patching legacy technical debt. Coordinate across our available frontier models in phases:

Phase 1 — Parallel Distillation & Handoff Package
Have two distinct frontier models (e.g., Primary Builder + Independent Architect) independently distill <legacy-repo> into a complete functional specification and handoff package. Requirements: clean architectural separation designed for parallel multi-agent development, 100% feature parity, and explicit documentation of every edge case and historical gotcha.

Phase 2 — Spec Audit Against Legacy Reality
Have a third independent model diff both functional specs and handoff packages against the actual legacy codebase, identifying contradictions, missing edge cases, and subtle behavioral details, then merge them into one authoritative specification.

Phase 3 — Clean-Room Rewrite
Without reading any legacy source code, have the Primary Builder rewrite the entire system from scratch using only the finalized specification, handoff package, and end-to-end tests against the live production site.

Phase 4 — Cross-Model Line-by-Line Parity & Bug Audits
1. Run two independent models in parallel to audit the rewritten codebase against every detail of the legacy repo for missing features, logic gaps, and UX parity, producing two separate audit reports.
2. Fix every verified gap, then clear all context and fan out N parallel subagents by feature module to compare functional and logical parity against the legacy system (ignoring code structure; checking behavior only).
3. Run another parallel bug and security vulnerability audit across both reviewer models and fix all findings.

Phase 5 — UI Unification, Shadow Rehearsal & Cutover
1. Standardize all frontend UI components and motion polish.
2. Export production data and run a shadow deployment in parallel for at least 6 hours with live monitoring, fixing every discrepancy automatically as it surfaces.
3. Run full end-to-end verification, execute a seamless cutover, optimize caching/CDN/page weight using real traffic metrics, and continue monitoring.
```

**Original 12-Step Production Playbook (English translation of Khazix's AIHOT run):**

```
1. Use Claude Opus 5.5 and GPT-6 Astra in parallel to distill the legacy project and design a handoff package. Requirements: decoupled architecture designed for parallel multi-agent development, preserving every feature and every subtle pitfall.
2. Use Claude Fable 5.1 to cross-check both models' functional specs and handoff packages against the legacy codebase, finding inconsistencies or omissions and filling every gap.
3. Without letting it see a single line of legacy code, have Claude Opus 5.5 perform a full clean-room rewrite based solely on the finalized functional spec, handoff package, and end-to-end tests against the live site (took ~12 hours).
4. Use Claude Fable 5.1 and GPT-6 Astra in parallel to audit the newly written project line by line against every detail of the legacy codebase, checking for missing features, edge cases, or UX regressions, producing two independent audit reports.
5. Have Claude Opus 5.5 address the audit findings; once done, clear all context and spawn N parallel subagents grouped by functional module to compare behavior against the legacy repo (ignoring implementation details and checking pure functional and logical parity).
6. Use Claude Fable 5.1 and GPT-6 Astra in parallel to hunt for all potential bugs and vulnerabilities, then have Opus 5.5 fix them.
7. Use Opus 5.5 to polish all frontend UI, unify shared components, redesign key screens, and add crisp JS+Canvas motion effects.
8. Export all legacy databases and run a live-server rehearsal with a 6-hour parallel shadow deployment under real-time monitoring, having Claude Opus 5.5 automatically fix every issue surfaced during the run.
9. Run full end-to-end testing with GPT-6 Astra.
10. Execute a seamless production cutover.
11. Use GPT-6 Astra with real production telemetry to optimize caching, CDN configuration, and page weight across the entire site.
12. Monitor production and iterate continuously.
```

**Notes**

- **Clean-room isolation (Step 3) is the secret weapon**: by prohibiting the rewriting agent from reading legacy source code, it cannot unconsciously copy legacy hacks, leaky abstractions, or tangled state machines—while Steps 4–5 bring the legacy codebase back strictly as a *behavioral oracle* for parity verification.
- **Shadow deployment (Step 8)** catches the real-world production quirks (data encoding edge cases, traffic bursts, cron timing, third-party API drift) that unit tests miss before any user traffic switches over.
- Swap the specific model names in the 12-step record (`Claude Opus 5.5`, `Claude Fable 5.1`, `GPT-6 Astra`) for whichever frontier models are strongest when you run it; the key property is **multi-model diversity** between distillation, clean-room authoring, and adversarial parity auditing.
- Compare with [Prompt 8 (Large legacy refactor)](08-large-refactor.md) and [Prompt 44 (Architecture de-entropy `/goal`)](44-architecture-de-entropy-goal.md) when an incremental in-place refactor is safer than a clean-room rewrite.

**Origin**

- [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2104833264661987610), Sep 29, 2026 — 222K views, 987 bookmarks (companion rewrite workflow post: 710K views, 3,000 bookmarks).
- Open-source reference implementation: [`KKKKhazix/AIHOT`](https://github.com/KKKKhazix/AIHOT).
- Original 12-step Chinese workflow preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/48-multi-model-distill-and-rewrite.md).
- Limit: executed in production by the author on AIHOT; not independently re-run by this repo. Open a PR with your result.
