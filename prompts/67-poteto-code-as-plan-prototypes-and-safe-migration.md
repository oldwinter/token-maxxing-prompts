> 🌐 [简体中文版](../zh-CN/prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [Back to README](../README.md)

# 67. Poteto code-as-plan: multi-prototype selection, dual-architecture & bug-preserving migration

> Author: **Lauren Tan (`@poteto`)** — official skill pack: [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> Compilation source: [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631) (Nov 30, 2026 — *"22 Ready-to-Use AI Prompts Distilled from `@poteto`'s 210 Posts & 8 Essays"*, Part 4/6: Prompts `#14–#16` + Bonus B).

Many AI coding tools push a *"plan mode"* where you spend an hour polishing a multi-thousand-word spec in chat. `@poteto` pours cold water on that habit: **a massive abstract plan is often just the illusion of progress.** Prose looks airtight on paper and explodes on contact with real code.

Her rule is **code as plan**: instead of debating architecture in the abstract, spend those tokens running 2–3 competing runnable prototypes and pick based on real UI, real timings, and real behavior. Notably, `@poteto` publicly reversed her own earlier March 2026 enthusiasm for multi-model *"roast my plan"* debates by November 2026—concluding that abstract multi-model critiques burn tokens nitpicking hypothetical edge cases that never occur in production. Put that compute into runnable prototypes and real measurements instead.

---

## Copy-paste prompts (`#14–#16` + Bonus B)

### 14. Reject v1 — build 2–3 competing runnable prototypes with real evidence

- **Direct `pstack` skills**: [`arena`](https://github.com/cursor/plugins/tree/main/pstack/skills/arena) (`/arena`) · [`principle-exhaust-the-design-space`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-exhaust-the-design-space)
- **Related repo prompt**: [Prompt #12 (`UI design tournament`)](12-ui-design-tournament.md)

```
Do not commit to a single proposal and start building. First build 2 or 3 small, runnable prototypes exploring genuinely different approaches to this feature. For any open question that can be answered by running an experiment, test it in the prototypes yourself instead of stopping to ask me. Run every option and show me side-by-side recordings, screenshots, and measured numbers so I can pick directly.
```

---

### 15. Sketch two architectural skeletons before cross-module changes (3 iron laws)

- **Direct `pstack` skills**: [`architect`](https://github.com/cursor/plugins/tree/main/pstack/skills/architect) (`/architect`) · [`principle-foundational-thinking`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-foundational-thinking) · [`principle-model-the-domain`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-model-the-domain)

```
Before writing implementation code, trace the call chain to map every module affected by this change. Then sketch two distinct architectural skeletons—core data types, public interfaces, and module boundaries only—and choose between them using three iron laws:
1. Every piece of state has exactly one owner.
2. There is exactly one canonical way to do each thing.
3. Callers need to know the minimum possible detail.

If halfway through implementation you find yourself adding patches everywhere or fighting the type checker, throw the skeleton away and redesign instead of piling hacks onto a bad structure.
```

Those three selection laws look simple, but they are disproportionately effective for AI-authored codebases: coding agents degrade fastest when a repo has three competing ways to do the same thing.

---

### 16. Large migration: verifiable small steps + preserve even existing bugs

- **Direct `pstack` skills**: [`principle-sequence-verifiable-units`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-sequence-verifiable-units) · [`figure-it-out`](https://github.com/cursor/plugins/tree/main/pstack/skills/figure-it-out)
- **Related repo prompts**: [Prompt #8 (`Large legacy refactor`)](08-large-refactor.md) · [Prompt #60 (`Loop-driven checklist refactors`)](60-loop-driven-checklist-debt-cleanup.md)

```
Break this large migration into a sequence of small, independent changes where every single step can be verified on its own. Attach UI or behavioral regression checks to every step. One strict non-negotiable rule: after migration, observable behavior must be 100% identical to before—even preserving pre-existing bugs verbatim. Never opportunistically "fix" business logic during a migration.
```

Preserving old bugs during a migration is a hard-won rule from engineers who have lived through botched rewrites. When you move house and remodel at the same time, you can never tell whether a breakage came from the move or from the "helpful" tweak. Separate the migration from behavior changes cleanly.

---

### Bonus B: Git & docs archaeology — never guess why legacy code exists

- **Direct `pstack` skills**: [`why`](https://github.com/cursor/plugins/tree/main/pstack/skills/why) (`/why`) · [`how`](https://github.com/cursor/plugins/tree/main/pstack/skills/how) (`/how`)
- **Related repo prompts**: [Prompt #4 (`Code archaeology`)](04-code-archaeology.md) · [Prompt #5 (`ADRs from real code`)](05-adrs-from-code.md)

When touching baffling legacy code, stop the AI from staring at source lines and inventing folklore about the original author's intent:

```
Do not guess why this code was written by staring at the source. Inspect the real Git commit history, past PR/review discussions, and related docs to explain why it exists. Quote the original authors directly, explicitly label any inference of your own as speculation, and state honestly when the historical record does not say.
```

---

## Notes & series navigation

- Notice the strategic discipline here: use `#14` (`/arena`) for UI/feature design space, `#15` (`/architect`) for cross-module boundaries, `#16` for zero-surprise migrations, and Bonus B (`/why`, `/how`) before touching mysterious legacy logic.
- **Series index**: [#64 Ambitious Targets](64-poteto-ambitious-targets-quartet.md) · [#65 Pre-Execution Alignment](65-poteto-pre-execution-alignment-and-meta-prompts.md) · [#66 Non-Coding Automation](66-poteto-non-coding-four-step-automation.md) · **#67 Code-as-Plan** *(this file)* · [#68 5-Tier Proof Ladder](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [#69 Guardrail Pyramid & Anti-Slop](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md).

## Origin

- Methodology & skills by **Lauren Tan (`@poteto`)** — open-source skill pack: [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Compiled in Simplified Chinese by [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631), Nov 30, 2026; verbatim Chinese prompts preserved in the [Simplified Chinese edition](../zh-CN/prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md).
- Limit: multi-prototype runs consume 2–3x more tokens up front; reserve `#14` for uncertain UX or architecture decisions rather than routine CRUD.
