> 🌐 [简体中文版](../zh-CN/prompts/54-anti-slop-taste-decision-log.md) · [Back to README](../README.md)

# 54. Anti-slop taste & design decision log

> Source: [Thariq (@trq212, Anthropic Claude Code team) on X](https://x.com/trq212/status/2136923689232855137) (Dec 26, 2026 · 828K views · 16,849 likes · 22,858 bookmarks in under 24 hours).

Append this two-sentence modifier to any non-trivial implementation prompt to kill silent "AI slop" defaults: instead of guessing your taste in silence and burying design trade-offs across a 30-file diff, the agent logs every unspecified judgment call alongside the alternatives it considered so you can audit and steer the product's taste in seconds.

**Copy-paste:**

```
while implementing this, keep a running list of the taste and design decisions you run into that weren't in my prompt. Output them for me at the end, along with the other options you considered for each one.
```

**Notes**

- **Why it beats micromanaging upfront**: You don't have to anticipate every edge case, micro-interaction, naming convention, or API boundary before starting. The agent stays unblocked during implementation while giving you a crisp decision table at review time.
- **Compounds into durable taste docs**: Any recurring choice you override in that end-of-run list is a prime candidate to codify into `docs/DESIGN.md`, `docs/PRODUCT.md`, or `CLAUDE.md` (see [Prompt 29](29-corrections-into-rules.md) and [Prompt 53](53-claude-code-2026-twelve-workflows.md)).
- **Works across domains**: Equally effective for frontend UI/UX polish, CLI ergonomics, error message wording, database schema trade-offs, and API design.

**Origin**

- [Thariq (@trq212) on X](https://x.com/trq212/status/2136923689232855137), Dec 26, 2026 — 828K views, 16,849 likes, 22,858 bookmarks.
- Verbatim two-sentence prompt preserved word for word.
- Limit: adds minimal token overhead, though very large multi-hour sessions benefit from writing the running list to a scratch Markdown file so context compaction doesn't drop early decisions.
