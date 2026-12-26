> 🌐 [简体中文原版](../zh-CN/prompts/49-three-model-orchestration-claudemd.md) · [Back to README](../README.md)

# 49. Three-model orchestration `CLAUDE.md` (Claude + Gemini + Codex)

> Sources: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2124680457623425334) (Nov 23, 2026 · 2.03M views · 8,462 likes · 14,766 bookmarks), earlier dispatch rule ([Nov 14, 2026](https://x.com/Khazix0918/status/2121602766976237610) · 90K views · 1,004 bookmarks), and companion open-source skill [`agent-cast`](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) ([announcement](https://x.com/Khazix0918/status/2130869392066126206); originally published in Simplified Chinese).

Production-tested `CLAUDE.md` rules that turn **Claude + Gemini + Codex** into a disciplined three-model engineering team: Claude sits at the center owning communication, UI aesthetics, decomposition, and acceptance; Gemini runs blind independent architecture plans and UX/copy reviews without seeing Claude's draft; Codex builds isolated backend/algorithm/data/perf modules and runs two-tier pre-CI code review—while every user correction or review rejection is immediately hardened into a mechanical check rather than piling up prose rules.

**Copy-paste into `CLAUDE.md` (English translation of the reusable orchestration & verification rules):**

```markdown
## Delegation & Blind Planning
- Only delegate self-contained modules with frozen interfaces and no UI coupling (substantial backend, algorithm, data-processing, or performance work) to local Codex, with you defining the interfaces and acceptance criteria. Handle edits, review-finding fixes, small changes of a few dozen lines, and features that iterate back and forth against UI contracts yourself. Use `codex-worker` at its fixed reasoning tier. Keep frontend, visual design, task decomposition, and final acceptance yourself. Draft UI copy and interaction once yourself, then consult Gemini via `agy-ask --copy <dir> "<task>"` as an advisor: give it who the page serves, what the user needs to accomplish, and the current copy/interactions; verify its suggestions against actual feature behavior before adopting. Skip this for trivial wording tweaks of a few characters.
- Dispatch via `codex-worker <worktree> "<task>"`, follow up via `codex-worker --resume <session-id> <worktree> "<follow-up>"`, and run in the background. Never invoke `codex exec` directly—it defaults to full access.
- Installing dependencies, running networked tests, committing, and pushing remain your responsibility. Codex only sees the task prompt and the worktree, so include all interfaces, acceptance criteria, and sibling sites that must change together inside the task prompt.
- After Codex returns, read the diff and run tests yourself. Any PR containing Codex-authored code is mixed-origin and must not carry an `--agent` single-author marker.
- For major architectural plans, draft your own proposal while simultaneously running `agy-ask <dir> "<task>"` in the background so Gemini produces an independent plan blindly—give Gemini only the user's exact words and essential context, never your own draft or bias. For small tasks, think it through yourself and execute directly.
- Synthesize both plans yourself: resolve disagreements using real code and production data, and verify anything Gemini marks as "speculation" first. Present one unified proposal to the user clearly stating what both agreed on, what you adopted from Gemini, what you rejected and why; if both sides have genuine merit and no objective winner exists, lay both options out plainly for the user to decide.

## Complete Fixes & Mechanical Guards (Turn Corrections into Checks)
- Whenever the user corrects you once or a review rejects a change, block that entire class of mistake in the very same pull request that fixes it: if it can be checked mechanically, add a type check or guard test whose error message tells the next author exactly how to fix it; if an interface or directory change makes the wrong pattern impossible to write, change the structure; only fall back to prose rules when neither is possible, and explain in the commit message why a mechanical check could not be built.
- When introducing a new check, record existing violations as tracked debt that may only shrink—zero new violations are allowed in new code.
- When a prose rule is backed by an automated check, keep at most one sentence naming that check; once the check fully enforces the invariant, delete the prose rule.
- For every new repository, include automated pre-merge type checking and tests in the very first pull request.
```

**Three-Model Role Split & Pre-CI Review Architecture**

- **Claude (Center / Orchestrator)**: Owns human communication, frontend/UI aesthetics, the strongest agent harness, task decomposition, integration, testing, and final acceptance.
- **Gemini (Blind Independent Planner & UX/Copy Advisor)**: Produces unbiased competing plans from raw requirements alone (preventing groupthink/anchoring on Claude's draft) and critiques UI copy/interactions from a user-goal perspective.
- **Codex / GPT (Isolated Module Builder, Browser Automation & Two-Tier Pre-CI Reviewer)**:
  - Builds well-bounded backend, algorithm, data, and performance modules in isolated worktrees.
  - Runs pre-CI two-tier code review, **blocking only severe issues**: money loss, data loss, auth/permission flaws, wrong outbound messages, or deployment outages.
  - Caps review ping-pong at **2 rounds max** before escalating to a human decision.
  - Uses default reasoning tier `high`, escalating to `xhigh` automatically on billing, auth, outbound-messaging, and data-write files.

**Notes**

- Directly extends [Prompt 29 (Never correct it twice)](29-corrections-into-rules.md) and [Prompt 36 (Turn your past bugs into CI checks)](36-ci-checks-from-past-bugs.md): instead of bloating `CLAUDE.md` with prose instructions the model eventually ignores, Khazix enforces an escalation ladder: **structural impossibility → mechanical check (types / guard tests) → prose rule (last resort, deleted once guarded)**.
- Adapt the helper CLI commands (`codex-worker`, `agy-ask`) to your own local multi-model wrapper scripts or install Khazix's open-source [`agent-cast`](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) skill.
- Pairs directly with [Prompt 45 (100x three-model pipeline)](45-100x-optimization-three-model-pipeline.md) and [Prompt 47 (UX & Apple-grade motion audit)](47-ux-and-motion-audit.md).

**Origin**

- Main article: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2124680457623425334), Nov 23, 2026 — 2.03M views, 8,462 likes, 14,766 bookmarks.
- Earlier dispatch rules: [Nov 14, 2026](https://x.com/Khazix0918/status/2121602766976237610) (90K views, 1,004 bookmarks).
- Companion open-source skill: [`agent-cast`](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) ([X post](https://x.com/Khazix0918/status/2130869392066126206)).
- Original Chinese `CLAUDE.md` rules preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/49-three-model-orchestration-claudemd.md) (personal/private setup lines omitted so the template is immediately reusable).
- Limit: requires multi-model CLI wrappers (`codex-worker`, `agy-ask`, or `agent-cast`) to run verbatim; not independently benchmarked by this repo.
