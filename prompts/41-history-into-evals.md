> 🌐 [简体中文版](../zh-CN/prompts/41-history-into-evals.md) · [Back to README](../README.md)

# 41. Turn agent failure history into evals

> Source: [@theo on X](https://x.com/theo/status/2136193760891724100), from his [thread of prompts](https://x.com/theo/status/2136193752117252340) (Dec 25, 2026).

Mine recurring failure cases from agent history across your entire fleet, build an editable local test environment that faithfully reproduces them, and hill-climb your system prompts, skills, tools, `CLAUDE.md`, and `AGENTS.md` directly via Claude Code subscription tokens before reset.

**Copy-paste:**

```
I want you to go through my entire history across the fleet, take all the failure cases you see popping up regularly, and help me turn them into an eval we can use to improve the quality of the tooling inside of this project. Ideally, we should be able to recreate the specific failure points our agents ran into with everything from the skills to the tools to the system prompt to the Claude and agentmd all included in a simple to edit and modify test environment.

Once you have stripped these use cases out and turned them into an eval, confirm that they still fail the way they did in my real-world usage. Once you have succeeded in this, I want to make them better. We should start iterating on those system prompts, on the skills, on the tools, in order to take a bad score in our own eval up to be as high as possible.

Make sure you actually use Claude Code directly in this eval because I want to take advantage of my subsidized tokens through my subscription. It resets in 4 hours, so do as much of this as you can until then and parallelize heavily.
```

**Notes**

- Adjust the `4 hours` window and tool name (`Claude Code`) to match your actual reset timer and subscription harness.
- Compare with [Prompt 15](15-agent-eval-harness.md) (comparing models/setups to find the cheapest one that passes each task type) and archived [Prompt 21](../archive/21-agent-trace-evals.md) (privacy-redacted local trace benchmark). This prompt focuses specifically on reproducing recurring fleet-wide failures and hill-climbing project tooling (`CLAUDE.md`, `AGENTS.md`, skills, tools, system prompts) with expiring subscription capacity.
- Hold back a few failure cases from tuning so you can verify your prompt/skill improvements generalize rather than overfit.

**Origin**

- [@theo on X](https://x.com/theo/status/2136193760891724100), Dec 25, 2026 — lead-in: *"Turn your history into evals:"* ([thread](https://x.com/theo/status/2136193752117252340)).
- Verbatim prompt from Theo's thread (added in this repo; [Prompt 15](15-agent-eval-harness.md) previously only borrowed the failure-reproduction rule).
- Limit: not yet run and measured by this repo. Open a PR with your result.
