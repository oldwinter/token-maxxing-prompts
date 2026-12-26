> 🌐 [简体中文原版](../zh-CN/prompts/46-ten-high-leverage-agent-prompts.md) · [Back to README](../README.md)

# 46. 10 high-leverage agent prompts for deep thinking and codebase audits

> Source: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2122268349707219333) (Nov 16, 2026 · 523K views · 6,345 likes · 8,403 bookmarks; originally published in Simplified Chinese).

A compact toolkit of 10 high-leverage prompts covering the full reasoning lifecycle—from first-principles root-cause analysis, problem reframing, second-order consequence modeling, and steelmanned falsification to Git archaeology, onboarding cognitive-load audits, slow-PR regression hunting, and systemic postmortems.

**Copy-paste (English translation of all 10 Chinese originals — pick the one that fits your task):**

```
1. Reason from first principles, find the most fundamental root cause, and fix it.

2. First ask clarifying questions about anything ambiguous to align on my preferences, then propose 3 distinct options.

3. Do not assume my framing of the problem is right. First analyze the underlying need I am actually trying to solve, and check whether I am mistaking a symptom for a cause or a means for an end. If there is a more worthwhile problem to solve, point it out directly.

4. Do not look only at the direct effect of this change. Trace its second-order and third-order consequences, paying special attention to potential impacts on other modules, user behavior, system complexity, and long-term maintenance cost.

5. Are there analogous solutions in other domains? Think broadly across disciplines to find the optimal solution.

6. Start by assuming your current best proposal is wrong. Take the stance of the strongest possible opponent and search for evidence, counterexamples, and edge cases that could overturn it. Then re-evaluate and see if a better solution exists.

7. Deeply analyze the entire codebase's Git history, key PRs, and architectural evolution. Distinguish which designs were intentional, which are legacy leftovers, and which were introduced to solve problems that no longer exist. Identify historical baggage that can be safely removed.

8. Imagine a very strong engineer who knows nothing about this project takes it over tomorrow. Evaluate the cognitive cost they would pay to understand the entire codebase, pinpoint confusing naming, over-abstraction, unclear responsibilities, and code that requires excessive implicit context, and propose a simplification plan.

9. Comprehensively analyze all PRs from the last <XX> days, identify the slowest ones or performance regressions, and check whether any introduced jank, latency, or optimization opportunities.

10. Conduct a comprehensive postmortem of all bugs, rework, rollbacks, and repeated edits over the last <XX> period. Do not just catalog what happened—analyze whether they share underlying root causes. Distill preventable systemic issues into project rules, automation, or Skills so we stop paying the same tax repeatedly.
```

**Notes**

- **Prompts 1–6 (Decision & Reasoning Upgrades)** work inside any active task before writing code: use #2 and #3 to avoid building the wrong thing, #4 and #6 to stress-test architectural trade-offs, and #1 and #5 when stuck on stubborn bugs or local optima.
- **Prompts 7–10 (Token-Maxxing Codebase Audits)** shine when you have surplus quota and full repository history:
  - Prompt #7 pairs with [Prompt 4 (Code archaeology)](04-code-archaeology.md).
  - Prompt #8 pairs with [Prompt 42 (Deep codebase slop audit)](42-slop-audit.md) and [Prompt 44 (Architecture de-entropy)](44-architecture-de-entropy-goal.md).
  - Prompt #10 pairs directly with [Prompt 6 (Mine into a skill)](06-mine-into-skill.md), [Prompt 29 (Never correct it twice)](29-corrections-into-rules.md), and [Prompt 36 (Past bugs into CI checks)](36-ci-checks-from-past-bugs.md).

**Origin**

- [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2122268349707219333), Nov 16, 2026 — 523K views, 6,345 likes, 8,403 bookmarks.
- All 10 original Chinese prompts preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/46-ten-high-leverage-agent-prompts.md).
- Limit: not yet run and measured individually by this repo. Open a PR with your result.
