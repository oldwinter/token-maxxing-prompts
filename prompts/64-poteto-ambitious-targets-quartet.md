> 🌐 [简体中文版](../zh-CN/prompts/64-poteto-ambitious-targets-quartet.md) · [Back to README](../README.md)

# 64. Poteto ambitious targets quartet: 100x rewrite, halve the codebase, bug-to-fuzz & hidden invariants

> Author: **Lauren Tan (`@poteto`)** — official skill pack: [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> Compilation source: [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631) (Nov 30, 2026 — *"22 Ready-to-Use AI Prompts Distilled from `@poteto`'s 210 Posts & 8 Essays"*, Part 1/6: Prompts `#1–#4`).

Asking an AI for small, polite tweaks is muscle memory left over from typing code by hand. As Lauren Tan (`@poteto`) warns, one of the most harmful instructions you can give a coding agent is *"make the smallest, quickest workaround."* Coding agents mimic whatever patterns already exist in the codebase: one sloppy patch today becomes the template tomorrow's agent copies across the whole repo—like weeds taking over a garden.

The antidote is to break the politeness habit and set targets that sound deliberately ambitious, forcing the model past surface-level band-aids into first-principles redesign, aggressive deletion, property/fuzz stress testing, and formal invariant verification.

---

## Copy-paste prompts (`#1–#4`)

### 1. 100x performance rewrite (when performance lags and you want a ground-up redesign)

- **Related `pstack` skills**: [`benchmark-checklist`](https://github.com/cursor/plugins/tree/main/pstack/skills/benchmark-checklist) · [`principle-redesign-from-first-principles`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-redesign-from-first-principles)
- **Related repo prompts**: [Prompt #28 (`Be delusional`)](28-be-delusional.md) · [Prompt #9 (`Benchmark optimization loop`)](09-benchmark-optimization-loop.md) · [Prompt #45 (`100x optimization three-model pipeline`)](45-100x-optimization-three-model-pipeline.md)

```
Make this logic 100x faster. Do not settle for minor micro-optimizations around the edges—find an order-of-magnitude speedup by rethinking the data structures, computation path, or overall architecture.
```

If you politely ask the agent to *"optimize this a bit,"* it will tweak two lines in a loop for a 3% gain. Demand 100x, and even if the real-world ceiling lands at 15x, you still jump an entire performance tier.

---

### 2. Delete half the code without breaking anything (when a mature codebase is bloated)

- **Related `pstack` skills**: [`principle-subtract-before-you-add`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-subtract-before-you-add) · [`principle-laziness-protocol`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-laziness-protocol)
- **Related repo prompts**: [Prompt #30 (`Delete first`)](30-delete-first.md) · [Prompt #44 (`Architecture de-entropy`)](44-architecture-de-entropy-goal.md)

```
Delete half the code without breaking any existing functionality. Identify all dead logic, duplicate wrappers, and unnecessary abstractions; subtract first and lay out a concrete cleanup plan.
```

Coding agents have a strong additive bias and rarely volunteer to delete code. Forcing subtraction removes maintenance baggage and directly cuts the context noise every future agent has to read.

---

### 3. Turn every past bug into property / fuzz stress tests (to build a regression safety net)

- **Related `pstack` skills**: [`correct`](https://github.com/cursor/plugins/tree/main/pstack/skills/correct) · [`tdd`](https://github.com/cursor/plugins/tree/main/pstack/skills/tdd)
- **Related repo prompts**: [Prompt #36 (`Past bugs into CI checks`)](36-ci-checks-from-past-bugs.md) · [Prompt #52 (`Brownfield bug guardrails hill-climb`)](52-brownfield-bug-guardrails-hillclimb.md)

```
Audit every historical bug we have fixed in this repo and turn each one into a property-based or fuzz stress test: encode the non-negotiable invariants that must always hold, and let the test runner generate thousands of extreme and randomized inputs to hammer the code so the same class of bug can never recur.
```

Standard unit tests only verify one or two hand-picked happy paths. Property Testing and Fuzz Testing lock down invariants (e.g., *"an account balance can never go negative"*) and slam the implementation with thousands of adversarial edge cases a human would never think to type.

---

### 4. Prove hidden system invariants or find counterexamples (for money, state transitions & concurrency)

- **Direct `pstack` skills**: [`create-formal-verification-skill`](https://github.com/cursor/plugins/tree/main/pstack/skills/create-formal-verification-skill) · [`statechart`](https://github.com/cursor/plugins/tree/main/pstack/skills/statechart)
- **Related repo prompt**: [Prompt #11 (`Implicit state machines`)](11-implicit-state-machines.md)

```
Identify every unstated, implicit invariant in this system that must always hold true. For each invariant, either prove it with a rigorous formal model or produce a concrete counterexample that violates it.
```

Production outages frequently break assumptions that engineers implicitly held in their heads but never enforced in code (for example, *"the same order must never be charged twice"*). Formal modeling (such as TLA+ or state-machine verification) used to be prohibitively expensive by hand; having an AI draft the model and hunt for counterexamples flips the ROI completely.

---

## Notes & series navigation

- **Series index (Lauren Tan / `@poteto` 22-prompt collection)**:
  - **#64** Ambitious Targets Quartet (`#1–#4`) *(this file)*
  - [#65 Pre-Execution Alignment & Meta-Prompting (`#5–#9`)](65-poteto-pre-execution-alignment-and-meta-prompts.md)
  - [#66 Non-Coding 4-Step Automation Sequence (`#10–#13` + Bonus A)](66-poteto-non-coding-four-step-automation.md)
  - [#67 Code-as-Plan: Multi-Prototype Selection & Safe Migration (`#14–#16` + Bonus B)](67-poteto-code-as-plan-prototypes-and-safe-migration.md)
  - [#68 5-Tier Proof Ladder & Attack the Premise (`#17–#19`)](68-poteto-five-tier-proof-ladder-and-attack-premise.md)
  - [#69 Inverted Guardrail Pyramid & Anti-Slop (`#20–#22`)](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)
- Pair this quartet with [#28 (`Be delusional`)](28-be-delusional.md) for concrete measurement guardrails (3x baseline runs, strict test preservation, and stop conditions) so ambitious rewrites stay honest.

## Origin

- Methodology & skills by **Lauren Tan (`@poteto`)** — open-source skill pack: [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Compiled in Simplified Chinese by [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631), Nov 30, 2026; verbatim Chinese prompts preserved in the [Simplified Chinese edition](../zh-CN/prompts/64-poteto-ambitious-targets-quartet.md).
- Limit: prompts are distilled from `@poteto`'s public posts, essays, and `pstack` skills; benchmark and verify against your own repo's tests before merging.
