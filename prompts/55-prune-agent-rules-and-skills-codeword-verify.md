> 🌐 [简体中文版](../zh-CN/prompts/55-prune-agent-rules-and-skills-codeword-verify.md) · [Back to README](../README.md)

# 55. 6-step agent rules & skills pruning audit with codeword negative control

> Source: [Tw93 (@HiTw93, author of Pake / Mole / Waza) on X](https://x.com/hitw93/status/2136827637171732903) (Dec 26, 2026 · 19.5K views · 297 bookmarks).

Every few months, delete 20%–30% of your agent rules, context files, and installed skills. As frontier models get smarter, old step-by-step workarounds actively hold them back and bloat every turn's context window. This 6-step audit trims default filler while protecting irreplaceable constraints, moves rules into the right loading layer verbatim before compressing, verifies zero lost constraints with a fresh subagent plus a codeword negative control, and freezes a permanent size ceiling.

**Copy-paste:**

```
Help me prune this project's agent context and my installed skills. Give me an approval checklist first; do not edit any files until I confirm.

1. Audit what loads on every turn first: root AGENTS.md / CLAUDE.md, global rules, unscoped .claude/rules, skill descriptions, and the memory index, with sizes for each. Most bloat isn't over-written; it's just loaded at the wrong time. Propose fix, delete, move, rewrite, or keep for each section with a one-line reason.

2. Cut defaults, never cut constraints. Delete advice a capable model already follows on its own, like "read before editing" or "run tests". Never delete what a model cannot guess: my preferences, rejected approaches and why, silent traps, half-sentence guardrails like "never writes" or "never uploads", dated decisions, or one-way-door rules around deleting data, spending money, publishing, or rewriting pushed history.

3. Put every rule in the right layer. Cross-project hard constraints stay global, workflows needing judgment go into skills, repo commands belong in project guides, and deterministic checks become scripts or hooks. Turn "before doing Y, read X" into a hook instead of a prompt. Check real invocation logs before calling a skill unused, and watch out for a root CLAUDE.md masking AGENTS.md.

4. Move verbatim first, then compress to goals. Move lines to path-scoped rules, nested AGENTS.md, or skill references/ word for word before tightening, so constraints never vanish during a rewrite. State what done looks like and what proof is required instead of step-by-step routes; only keep strict order when order is the constraint.

5. Verify with a fresh agent and a codeword. Hand only the deleted lines and the repo, without your reasoning, to a separate agent to check by key nouns whether any constraint disappeared. Plant a codeword in a moved file, open a new session, read a matching file to confirm it loads, and a non-matching file as a negative control.

6. Freeze a ceiling. Add a lightweight size check to our verification script so the always-loaded context can only shrink over time, never silently grow back.
```

**Notes**

- **Approval-first safety**: Because the prompt demands an approval checklist before editing anything, you can safely run it on large multi-repo agent setups and inspect every proposed deletion first.
- **Why the codeword + negative control test matters (Step 5)**: Path-scoped rules and nested `AGENTS.md` files silently fail when glob patterns or root file precedence (`CLAUDE.md` masking `AGENTS.md`) misbehave. Planting a unique codeword and testing both a matching file (positive control) and an unrelated file (negative control) proves the routing actually works.
- **Complements [Prompt 27](27-claude-harness-audit.md)**: Prompt 27 hunts outdated Claude-specific code workarounds in your agent harness; this prompt audits your human-authored `AGENTS.md`, `CLAUDE.md`, `.claude/rules`, skills, and hooks across any coding agent, and locks in a ratchet ceiling.

**Origin**

- [Tw93 (@HiTw93) on X](https://x.com/hitw93/status/2136827637171732903), Dec 26, 2026 — 19.5K views, 297 bookmarks.
- Verbatim 6-step prompt preserved word for word.
- Limit: not yet run and measured by this repo. Open a PR with your before/after always-loaded token counts.
