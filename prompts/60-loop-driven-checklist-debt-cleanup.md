> 🌐 [简体中文版](../zh-CN/prompts/60-loop-driven-checklist-debt-cleanup.md) · [Back to README](../README.md)

# 60. Loop-driven debt cleanup & checkpoint-resumable `checklist.md` refactors

> Source: [Peter Steinberger (@steipete) on X](https://x.com/steipete/status/2063697162748260627) (Jun 7, 2026 · 8.71M views · 19,888 likes · 14,260 bookmarks) & [4-day self-building E2E loop](https://x.com/steipete/status/2065650561484267540) (Jun 13, 2026), paired with production `/loop` commands by [0xSero (@0xSero)](https://x.com/0xSero/status/2045762761842397368) (Apr 19, 2026).

Stop hand-prompting coding agents one turn at a time—design durable **loops** backed by an explicit, checkpointed Markdown tracker (`checklist.md` or `docs/refactor/*.md`) so recurring `/loop` ticks or overnight runs systematically burn through thousands of lint/type errors, technical debt items, and multi-day migrations without losing state across context resets or errors.

**Peter Steinberger's Core Maxim (Verbatim)**

> *"You shouldn’t be prompting coding agents anymore. You should be designing loops that prompt your agents."*

**Copy-paste:**

## 1. Production `/loop` Checkpoint Commands (Verbatim from [@0xSero](https://x.com/0xSero/status/2045762761842397368))

```
/loop 45min please go over checklist.md find the next incomplete task, and see to it being completed, run tests and update the checklist and status with progress
```

```
/loop 30min continue our compression process based on checklist.md if it errors fix it from latest checkpoint
```

## 2. Debt-Tracker & Un-Slop Discovery Prompt ([@steipete](https://x.com/steipete/status/2063697162748260627) Pattern)

Run this once to build the persistent tracker (`docs/refactor/debt-tracker.md` / `checklist.md`), then drive it with `/loop` above:

```
Read the codebase thoroughly first—do not edit any code yet. Now that you read the code, what can we improve?

Compile a prioritized, checkpoint-resumable tracker in `docs/refactor/checklist.md` covering:
- High-count mechanical debt (lint errors, type-safety holes, deprecated APIs, dead code)
- Structural slop and duplicated logic that slows down both humans and agents
- Verification command(s) required before marking each item done

Break every group into small, independent, verifiable tasks with `- [ ]` checkboxes, explicit file scopes, and a status/checkpoint log at the top so a recurring `/loop` session can pick up the next incomplete item, run tests, commit cleanly, and recover from the latest checkpoint if any run errors or hits a quota reset.
```

**Notes**

- **Why a disk-backed `checklist.md` makes loops unstoppable**: Context compaction, rolling 5-hour quota caps, and transient build errors break long single-session prompts. Externalizing progress into `checklist.md` (or `docs/refactor/*.md`) turns every `/loop` tick into an idempotent state transition: read state → complete next unchecked item → run tests → commit → check box.
- **Scale proven in the wild**: Using this debt-tracker + loop architecture, Peter Steinberger cleared ~6,000 lint/type issues overnight and ran a 4-day end-to-end self-building loop ([`2065650561484267540`](https://x.com/steipete/status/2065650561484267540)).
- **Choosing the tick interval**: Match `/loop 30min` or `/loop 45min` to your test suite duration and task size—long enough for one bounded unit of work to finish cleanly, short enough that failures self-heal quickly from the latest checkpoint.
- Compare with [Prompt 8 (Large legacy refactor)](08-large-refactor.md), [Prompt 42 (SLOP AUDIT)](42-slop-audit.md), and [Prompt 44 (Architecture de-entropy `/goal`)](44-architecture-de-entropy-goal.md).

**Origin**

- [Peter Steinberger (@steipete) on X](https://x.com/steipete/status/2063697162748260627), Jun 7, 2026 — 8.71M views, 19,888 likes, 14,260 bookmarks; follow-up [4-day E2E loop](https://x.com/steipete/status/2065650561484267540), Jun 13, 2026.
- [0xSero (@0xSero) on X](https://x.com/0xSero/status/2045762761842397368), Apr 19, 2026 — both `/loop` commands preserved verbatim.
- Limit: always run inside an isolated branch/worktree and ensure each loop tick runs automated tests before checking off an item, or broken state can cascade across ticks.
