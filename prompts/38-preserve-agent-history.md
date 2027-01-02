> 🌐 [简体中文版](../zh-CN/prompts/38-preserve-agent-history.md) · [Back to README](../README.md)

# 38. Preserve agent history for at least 6 months

> Source: [@theo on X](https://x.com/theo/status/2136193754206015597), from his [thread of prompts](https://x.com/theo/status/2136193752117252340) (Dec 24, 2026).

Audit every coding agent configuration across all of your machines and ensure session history is retained for at least 6 months. A light prerequisite win that unlocks every downstream log-audit and eval workflow.

**Copy-paste:**

```
Go through all the agent configs on all my machines for the code agents I use, such as Claude Code, Codex, Antigravity etc. Make sure they all preserve history for at least 6 months.
```

**Notes**

- Many high-leverage token-maxxing workflows depend on months of real session logs, including [Prompt 22](22-usage-autopsy.md), [Prompt 32](32-agent-wait-audit.md), [Prompt 34](34-delete-useless-tests.md), [Prompt 39](39-audit-compute-bottlenecks.md), and [Prompt 41](41-history-into-evals.md).
- For Claude Code, check `cleanupPeriodDays` in `~/.claude/settings.json` (set it to at least `180`). Other agents store retention or compaction rules in their own local config files or databases.
- Before modifying configs on remote machines, verify disk headroom and whether any local log-rotation cron jobs prune agent directories separately.

**Origin**

- [@theo on X](https://x.com/theo/status/2136193754206015597), Dec 24, 2026 — lead-in: *"This one is light, but it's an easy W that helps the others in the future:"* ([thread](https://x.com/theo/status/2136193752117252340)).
- Verbatim prompt from Theo's thread (added in this repo; previously only referenced as a footnote in [Prompt 22](22-usage-autopsy.md) and [Prompt 32](32-agent-wait-audit.md)).
- Limit: not yet run and measured by this repo. Open a PR with your result.
