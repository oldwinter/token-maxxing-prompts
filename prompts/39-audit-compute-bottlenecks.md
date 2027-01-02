> 🌐 [简体中文版](../zh-CN/prompts/39-audit-compute-bottlenecks.md) · [Back to README](../README.md)

# 39. Audit compute bottlenecks (COMPUTE WINS)

> Source: [@theo on X](https://x.com/theo/status/2136193755938222190), from his [thread of prompts](https://x.com/theo/status/2136193752117252340) (Dec 24, 2026).

Mine your agent session history for CPU, RAM, and compute availability bottlenecks, optimize the codebase and workflows to use less compute, and open ranked PRs so you can run more agents in parallel.

**Copy-paste:**

```
Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.
```

**Notes**

- Run this early in a token-maxxing session: lowering per-agent CPU and RAM footprint directly multiplies how many parallel worktrees and subagents your machine can sustain.
- Distinct from [Prompt 32](32-agent-wait-audit.md), which audits slow tool calls and wall-clock waiting (`TOOL CALL WINS`), and [Prompt 22](22-usage-autopsy.md), which audits token consumption.
- Works best once your agents preserve sufficient session history (see [Prompt 38](38-preserve-agent-history.md)).

**Origin**

- [@theo on X](https://x.com/theo/status/2136193755938222190), Dec 24, 2026 — lead-in: *"Do this one first, it will help your agents do more in parallel:"* ([thread](https://x.com/theo/status/2136193752117252340)).
- Verbatim prompt from Theo's thread (added in this repo).
- Limit: not yet run and measured by this repo. Open a PR with your result.
