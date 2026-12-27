> 🌐 [简体中文版](../zh-CN/prompts/52-brownfield-bug-guardrails-hillclimb.md) · [Back to README](../README.md)

# 52. Brownfield bug-history guardrails hill-climb & 3 Big Asks

> Source: [Boris Cherny (@bcherny, Creator of Claude Code at Anthropic) on X](https://x.com/bcherny/status/2136639215517786301) (Dec 26, 2026 · 284K views · 4,853 bookmarks), his [brownfield follow-up quote-tweet](https://x.com/bcherny/status/2136982002243101156) (Dec 27, 2026 · 222K views · 1,963 bookmarks), and companion Big Asks by [Vivian Cromwell (@viviancromwell)](https://x.com/viviancromwell/status/2136634784550093103) (Dec 26, 2026 · 86K views · 930 bookmarks).

Turn a mature brownfield repository's entire bug and regression history into durable, low-maintenance CI guardrails via an overnight hill-climbing loop, paired with three outcome-oriented "Big Ask" prompts that convert lingering maintenance debt into continuously enforced invariants.

**Copy-paste (Boris Cherny's verbatim brownfield hill-climb prompt):**

```
Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules where possible. Make sure your fixes are robust and won’t quickly regress as the codebase evolves. Hill climb until you find the guardrails that would have prevented 90% of past breakages.
```

**Companion Big Asks (verbatim from [@viviancromwell](https://x.com/viviancromwell/status/2136634784550093103)):**

```
1) Keep every check green, and tell me only when a person is needed.
2) Make every page on the site load in under one second, and keep it there.
3) Read every doc in the repo and fix each line that no longer matches the code.
```

**Field Notes & Expectations**

- **Realistic hill-climb target on large brownfield repos**: Boris noted in his Dec 27 follow-up (*"A fun prompt to try on large brownfield codebases"*) that *"Claude struggles to hit 90% but on the Claude Code codebase it hit like 30-40% pretty easily after working overnight."* Asking for 90% creates strong backpressure so the agent doesn't stop after writing two trivial lint rules.
- **Prefer static types and lint rules over brittle tests**: Simple structural checks (strict TypeScript types, custom ESLint/AST rules, schema validators) survive refactors much better than narrow unit tests pinned to specific past bug reports.
- **How this complements [Prompt 36](36-ci-checks-from-past-bugs.md)**: Prompt 36 adapts Boris's original paragraph with a strict 6-step replay harness (including a 10-bug held-back validation set and baseline file) measured on a 297-commit repo. Keep this entry (`#52`) when you want Boris's uncluttered verbatim prompt for a large brownfield codebase or want to run Vivian's three companion Big Asks as scheduled routines.

**Origin**

- [Boris Cherny (@bcherny) on X](https://x.com/bcherny/status/2136639215517786301), Dec 26, 2026 — 284K views, 4,853 bookmarks.
- [Boris Cherny (@bcherny) brownfield follow-up on X](https://x.com/bcherny/status/2136982002243101156), Dec 27, 2026 — 222K views, 1,963 bookmarks.
- [Vivian Cromwell (@viviancromwell) on X](https://x.com/viviancromwell/status/2136634784550093103), Dec 26, 2026 — 86K views, 930 bookmarks.
- Limit: hitting 30–40% coverage overnight on a large brownfield repo is typical; bugs rooted in external config, UI tuning, or third-party state rarely reduce to static CI checks.
