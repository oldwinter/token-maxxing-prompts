> 🌐 [简体中文版](../zh-CN/prompts/58-declarative-success-criteria-naive-first-loop.md) · [Back to README](../README.md)

# 58. Declarative success criteria & naive-first optimization loop

> Source: [Andrej Karpathy (@karpathy) on X](https://x.com/karpathy/status/2015883857489522876) (Jan 26, 2026 · 7.89M views · 40,730 likes · 36,849 bookmarks).

Flip how you instruct coding agents from imperative step-by-step micromanagement to **declarative success criteria** with a **naive-first correctness oracle** and explicit **anti-fallibility guardrails**—letting the agent loop longer against real tests and browser MCPs while blocking the classic LLM failure modes (silent assumptions, sycophancy, 1,000-line bloat, and collateral deletions).

**Karpathy's Core Principles (Verbatim Excerpt)**

> *"Don't tell it what to do, give it success criteria and watch it go. Get it to write tests first and then pass them. Put it in the loop with a browser MCP. Write the naive algorithm that is very likely correct first, then ask it to optimize it while preserving correctness. Change your approach from imperative to declarative to get the agents looping longer and gain leverage."*

**Copy-paste (Declarative Success-Criteria + Anti-Fallibility Prompt):**

```
Goal & Success Criteria (declarative — you own the implementation path):
- Outcome required: <describe the observable behavior, invariant, or performance target>
- Verification loop: <tests, benchmarks, or browser MCP checks that define "done">

Execution Protocol:
1. Surface assumptions first. Before writing code, list every ambiguity, assumption, or trade-off you notice. Push back if my framing has a flaw or a simpler alternative exists—do not be sycophantic.
2. Tests & naive baseline first. Write automated tests covering the success criteria (including edge cases), then implement the simplest, naive algorithm that is obviously correct and passes every test.
3. Optimize while preserving correctness. Only after the naive reference passes all tests (and, for UI flows, passes end-to-end checks via a browser MCP), iterate to optimize speed, memory, or UX—re-running the full verification suite after every change to prove behavioral equivalence.
4. Anti-bloat & hygiene guardrails:
   - Do not write 1,000 lines of overcomplicated abstractions when 100 clear lines suffice.
   - Never modify or delete orthogonal code, comments, or unrelated files as side effects.
   - Clean up any dead code, temporary scaffolding, or unused helpers you leave behind before finishing.

Keep looping until every success criterion passes cleanly, then summarize the naive baseline vs. final optimized result and any open assumptions.
```

**Notes**

- **Why "naive-first" unlocks autonomous optimization**: Without a simple, obviously-correct baseline, an agent optimizing on the first pass often introduces subtle edge-case bugs that its own tests miss. Differential testing the optimized version against the naive reference gives you a rock-solid oracle.
- **Anti-fallibility discipline**: Karpathy's Jan 2026 field notes highlighted that LLMs fail most often not from raw syntax errors, but from silently guessing through ambiguity, agreeing with bad premises, over-engineering abstractions, and deleting unrelated comments/code. Putting those four rules directly in the prompt (or `CLAUDE.md` / `AGENTS.md`) cuts review churn dramatically.
- Pairs directly with [Prompt 53 (Workflow #6: high-level outcomes)](53-claude-code-2026-twelve-workflows.md) and [Prompt 57 (`autoresearch`)](57-autoresearch-single-metric-overnight-loop.md).

**Origin**

- [Andrej Karpathy (@karpathy) on X](https://x.com/karpathy/status/2015883857489522876), Jan 26, 2026 — 7.89M views, 40,730 likes, 36,849 bookmarks.
- Verbatim Leverage excerpt preserved above; runnable prompt distills Karpathy's Leverage and Fallibility sections into a single copy-paste block.
- Limit: works best when the task has executable tests, differential checks, or a browser MCP in the loop; pure aesthetic work still needs visual references (see [Prompt 37](37-professional-grade-iterative-polish.md)).
