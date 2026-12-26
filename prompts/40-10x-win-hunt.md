> 🌐 [简体中文版](../zh-CN/prompts/40-10x-win-hunt.md) · [Back to README](../README.md)

# 40. 10x Win Hunt (10WH)

> Source: [@theo on X](https://x.com/theo/status/2136193758953976207) (inspired by [@tobi](https://x.com/tobi)), from his [thread of prompts](https://x.com/theo/status/2136193752117252340) (Dec 25, 2026).

Have a supervising agent spawn a separate Opus thread convinced there is a hidden 10x+ runtime performance win, fan out measurement-first subagents into isolated worktrees under worst-case conditions, file ranked `10WH` PRs, and periodically nudge the thread whenever it stalls.

**Copy-paste:**

```
I have a fun job for you. I want you to make another Opus thread and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

Start by making a new thread with the following prompt:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
```

**Notes**

- Unlike [Prompt 28](28-be-delusional.md) (a single-thread ambitious ask that only cites Theo's follow-up line in its notes) or [Prompt 9](09-benchmark-optimization-loop.md) (a single-target benchmark loop), this prompt sets up a two-tier supervisor/worker loop with dedicated per-win worktrees, stress-condition testing, and risk-hardening follow-ups.
- Set a clear outer stop condition or time cap so the 1–2 hour check-in loop eventually terminates once genuine wins dry up.
- Never let the agent edit benchmarks or weaken correctness tests to claim a speedup; verify every PR's before/after numbers on the same workload.

**Origin**

- [@theo on X](https://x.com/theo/status/2136193758953976207), Dec 25, 2026 — lead-in: *"Make your codebase faster (inspired by @tobi prompt):"* ([thread](https://x.com/theo/status/2136193752117252340)).
- Verbatim prompt from Theo's thread (added in this repo).
- Limit: not yet run and measured by this repo. Open a PR with your result.
