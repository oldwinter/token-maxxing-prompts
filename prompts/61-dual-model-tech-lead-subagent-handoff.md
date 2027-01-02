> 🌐 [简体中文原版](../zh-CN/prompts/61-dual-model-tech-lead-subagent-handoff.md) · [Back to README](../README.md)

# 61. Dual-model cross-fill planning, Tech-Lead subagent delegation & cross-session handoff

> Source: [宝玉 (@dotey) on X](https://x.com/dotey/status/2132331712168210781) (Dec 14, 2026 · 54K views · 224 bookmarks) and [cross-session handoff guide](https://x.com/dotey/status/2108072320317145306) (Oct 8, 2026 · 45K views · 195 bookmarks; originally published in Simplified Chinese).

A three-part daily orchestration workflow for burning reset quotas smoothly without losing architectural quality or session continuity: (1) cross-fill plans across two frontier models (`Fable 5.2` and `GPT-6.3 Astra`), (2) cast the main session strictly as a **Tech Lead** that delegates implementation to `opus` subagents while you keep queuing tasks, and (3) hand off unfinished work cleanly across Codex, Claude Code, or any other coding agent.

**Copy-paste (English translations of the Chinese originals):**

### 1. Dual-Model Planning & Cross-Fill

Ask **Fable 5.2** and **GPT-6.3 Astra** independently to draft implementation plans for the same requirement. Pick the stronger plan, add your own review comments, then feed the second model's plan into it to fill gaps (reusable template based on `@dotey`'s workflow):

```
Here is my review feedback on your plan, plus an independent alternative plan drafted by another model. Cross-check both plans to fill any gaps, catch missed edge cases, reconcile trade-offs, and produce one unified final implementation plan.
```

### 2. Tech Lead Subagent Delegation (Main Session = Orchestrator & Reviewer)

Enable 1M context and configure `/autocompact 300k` so the Tech Lead session stays sharp across many queued tasks, then start execution with:

```
Implement the plan in full. Note that your responsibility is orchestration, design, and acceptance review—delegate the concrete execution work to opus subagents.
```

While subagents execute, keep queuing subsequent tasks to the Tech Lead session so work pipelines continuously without idle waits.

### 3. Cross-Session Continuity & Universal Handoff

- **Codex**: Copy the Session deeplink from the source run and paste it directly into a new Codex session to inherit context.
- **Claude Code** (pulling context from an existing named session):

```
There is a Claude Code session named "[Session name as shown in the list]"—please read it to pick up the context.
```

- **Universal Agent-to-Agent Handoff Document**:

```
Write a Handoff document for the task currently on your plate so I can hand it over to another Agent. Make sure it can seamlessly resume right where you left off and get up to speed on the full context quickly.
```

**Notes**

- **Why "Tech Lead + subagents + `/autocompact 300k`"** shines on large resets: Keeping the main session out of noisy file-by-file edits preserves high-level architectural memory and lets you stack a continuous queue of tasks while parallel `opus` subagents absorb the heavy implementation tokens.
- **When to use each continuity method**: Native session links/reads are fastest inside the same tool (Codex → Codex or Claude Code → Claude Code); the universal Handoff doc works across different agent harnesses (e.g., Claude Code → Codex, or when starting a fresh worktree after hitting a cap).
- Compare with [Prompt 45 (Three-model explore/falsify/execute pipeline)](45-100x-optimization-three-model-pipeline.md) and [Prompt 49 (Three-model orchestration `CLAUDE.md`)](49-three-model-orchestration-claudemd.md).

**Origin**

- [宝玉 (@dotey) on X](https://x.com/dotey/status/2132331712168210781), Dec 14, 2026 — 54K views, 224 bookmarks.
- [宝玉 (@dotey) on X](https://x.com/dotey/status/2108072320317145306), Oct 8, 2026 — 45K views, 195 bookmarks.
- Verbatim Chinese prompts in Sections 2–3 (plus matching Section 1 cross-fill template) are preserved in the [Simplified Chinese edition](../zh-CN/prompts/61-dual-model-tech-lead-subagent-handoff.md).
- Limit: `/autocompact 300k` and 1M context settings depend on your Claude Code version and plan tier; adjust thresholds if your workspace hits compaction earlier.
