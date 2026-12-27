> 🌐 [简体中文版](../zh-CN/prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md) · [Back to README](../README.md)

# 69. Poteto inverted guardrail pyramid: repeat-mistake encoding, comment weeding & anti-slop anti-sycophancy

> Author: **Lauren Tan (`@poteto`)** — official skill pack: [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> Compilation source: [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631) (Nov 30, 2026 — *"22 Ready-to-Use AI Prompts Distilled from `@poteto`'s 210 Posts & 8 Essays"*, Part 6/6: Prompts `#20–#22`).

Once coding agents ship fast, the final bottleneck hits immediately: **you find yourself correcting the exact same small mistakes every day**—remind it today, open a fresh session tomorrow, and it forgets everything.

`@poteto` solves this with an **Inverted Effort Pyramid**. Most teams invest backward, exhausting themselves at the bottom on manual line-by-line review and bloated prose instruction files. She flips the pyramid and puts maximum effort at the top—where guardrails are hardest, cost zero tokens at runtime, and enforce permanently:

| Priority | Guardrail Layer | Why It Scales |
|---:|---|---|
| **1 (Highest)** | **Architecture & strong types** | Makes invalid code unrepresentable / impossible to compile |
| **2** | **Automated checks, Lint rules & tests** | Machines catch mistakes at zero marginal token cost—and error messages teach the exact fix |
| **3** | **Minimal prose rules (`AGENTS.md` / `CLAUDE.md`)** | Reserved strictly for judgment calls machines cannot check |
| **4 (Lowest)** | **Manual line-by-line Code Review** | Last resort, not the primary defense |

She even banned **99% of code comments** in her team's repo via automated lints: a long comment explaining *"why we did this temporary hack"* is a confession of bad code—it rots quickly and trains the next AI reading the file to imitate the hack. If code needs a paragraph to be understood, rename it or write a test.

---

## Copy-paste prompts (`#20–#22`)

### 20. Mine repeated AI mistakes & weld them into hard checks (prove each fails on past bugs)

- **Direct `pstack` skills**: [`correct`](https://github.com/cursor/plugins/tree/main/pstack/skills/correct) (`/correct`) · [`principle-encode-lessons-in-structure`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-encode-lessons-in-structure) · [`no-prose`](https://github.com/cursor/plugins/tree/main/pstack/skills/no-prose) (`/no-prose`)
- **Related repo prompts**: [Prompt #29 (`Never correct it twice`)](29-corrections-into-rules.md) · [Prompt #36 (`Past bugs into CI checks`)](36-ci-checks-from-past-bugs.md) · [Prompt #52 (`Brownfield bug guardrails hill-climb`)](52-brownfield-bug-guardrails-hillclimb.md)

```
Review my recent chat transcripts, code review comments, and Git history to catalog recurring classes of mistakes AI agents keep making in this repo. For every mistake pattern that occurred more than twice, eliminate it permanently in strict hardest-to-softest order:
1. Redesign the architecture so the bug cannot exist.
2. Constrain it with strong types.
3. Add an automated check or Lint rule whose error message explicitly states the correct replacement.
4. Add a behavioral test.
5. Write prose rules only as a last resort.

Critical acceptance gate: prove every newly added check by running it against a real historical buggy snippet or commit and confirming it actually fails and blocks the mistake.
```

The must-fail historical verification step is non-negotiable: a lint rule that passes smoothly without ever being proven against a real past bug is very likely broken or misconfigured.

---

### 21. Weed out workaround comments, noise comments & lint-disable escapes

- **Direct `pstack` skill**: [`no-comments`](https://github.com/cursor/plugins/tree/main/pstack/skills/no-comments) (`/no-comments`)

```
Scan this repository for all comments explaining temporary workarounds, redundant noise comments, and lint-disable / check-suppression escape hatches. Produce a cleanup plan separating:
- Workarounds masking bad design that should be fixed at the root via refactoring
- Noise comments that can be deleted outright

Wherever a pattern can be converted into an automated Lint or CI rule to prevent it from coming back, provide that rule too.
```

---

### 22. De-slop writing & explicit permission to push back (Anti-Slop + Anti-Sycophancy)

- **Direct `pstack` skills**: [`unslop`](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) (`/unslop`) · [`technical-writing`](https://github.com/cursor/plugins/tree/main/pstack/skills/technical-writing)
- **Related repo prompt**: [Prompt #54 (`Anti-slop taste & design decision log`)](54-anti-slop-taste-decision-log.md)

```
Rewrite this text to completely remove AI slop: strip em-dashes, ban "not just X, but Y" rhetorical templates, cut polite throat-clearing openings and customer-support sign-offs, and replace vague abstract buzzwords with concrete actions and numbers. Then inspect every sentence—delete any generic fluff that could be pasted verbatim into another project's document without changing a word.

Also remember: disagreement and pushback are completely welcome. If a proposal or requirement does not hold up, point out the flaw directly instead of flattering me or agreeing just to be agreeable.
```

That single deletion test—*"delete any sentence that could be pasted verbatim into another project's doc"*—instantly cuts writing bloat in half across technical docs, PRDs, and everyday prose.

---

## Notes & installing official `pstack`

- Models refresh every few months and UIs churn, but the core workflow for working with a fast AI partner stays constant: **ask boldly (`#64`), align before acting (`#65`–`#66`), prototype instead of over-planning (`#67`), demand runtime proof (`#68`), and weld repeated fixes into hard structural checks (`#69`).**
- To install Lauren Tan's official open-source skill pack directly in Cursor or Claude Code, browse [`github.com/cursor/plugins/tree/main/pstack`](https://github.com/cursor/plugins/tree/main/pstack). Two main entry points cover most sessions: invoke [`poteto-mode`](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode) when you want rigorous execution, or ask `/poteto-help` when you aren't sure which skill fits.
- **Series index**: [#64 Ambitious Targets](64-poteto-ambitious-targets-quartet.md) · [#65 Pre-Execution Alignment](65-poteto-pre-execution-alignment-and-meta-prompts.md) · [#66 Non-Coding Automation](66-poteto-non-coding-four-step-automation.md) · [#67 Code-as-Plan](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [#68 5-Tier Proof Ladder](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · **#69 Guardrail Pyramid & Anti-Slop** *(this file)*.

## Origin

- Methodology & skills by **Lauren Tan (`@poteto`)** — open-source skill pack: [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Compiled in Simplified Chinese by [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631), Nov 30, 2026; verbatim Chinese prompts preserved in the [Simplified Chinese edition](../zh-CN/prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md).
- Limit: aggressive comment deletion (`#21`) works best once your repo has clear naming and strong test coverage—keep brief "why" comments only where an external constraint cannot be expressed in code or tests.
