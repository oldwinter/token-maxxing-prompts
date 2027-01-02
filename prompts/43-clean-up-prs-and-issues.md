> 🌐 [简体中文版](../zh-CN/prompts/43-clean-up-prs-and-issues.md) · [Back to README](../README.md)

# 43. Clean up stale PRs and issues

> Source: [@theo on X](https://x.com/theo/status/2136193765660610755), from his [thread of prompts](https://x.com/theo/status/2136193752117252340) (Dec 24, 2026).

Review every single open PR and issue at scale (~30 concurrent agents), protect anything touched by a maintainer in the last 7 days, present totals, 20 edge-case examples, and 3 sample comments for approval, then recheck activity and bulk-close with reopenable explanations.

**Copy-paste:**

```
This repo has too many PRs and open issues right now. Help me close as many as possible without losing anything important. Code is cheap nowadays thanks to agents, operate accordingly.

Review every issue and PR currently open in this repo. Every single one. Use workflows, with about 30 agents at a time so you don't take down this machine. Be conscious of ram and cpu usage.

Make sure each reviewer reads the whole pr/issue, checks it against the current code, recent commits and past closed items. Close it if it's fixed, a duplicate, stale, out of scope or too small to matter. Lean toward closing. We can always reopen.

Anything that was touched by a maintainer in the last 7 days should be left alone.

Before you close anything, show me the totals, 20 examples including the ones you're least sure about, and 3 sample comments.

Once I approve, recheck each one for new activity right before closing it. Leave a short reason, and say it was an automated pass and we'll reopen it if we got it wrong. Try to be efficient with GitHub rate limits (look at T3 Code's repo if you want help being more efficient with them). Finish with the open items I should look at first.
```

**Notes**

- Unlike [Prompt 7](07-repo-maintenance.md) (which is strictly read-only and never closes or comments), this is a two-phase review-then-execute cleanup workflow with explicit safeguards: a 7-day maintainer-touch exclusion, pre-close human approval on totals/20 examples/3 sample comments, and a race-condition activity recheck immediately before closing.
- Tune the concurrency cap (`30 agents`) down if your machine has limited RAM or if you are sharing a GitHub API token across multiple jobs.
- Batch GraphQL queries or local caching of issue/PR metadata helps avoid hitting GitHub REST rate limits on large backlogs.

**Origin**

- [@theo on X](https://x.com/theo/status/2136193765660610755), Dec 24, 2026 — lead-in: *"Clean up useless PRs and issues:"* ([thread](https://x.com/theo/status/2136193752117252340)).
- Verbatim prompt from Theo's thread (added in this repo).
- Limit: not yet run and measured by this repo. Open a PR with your result.
