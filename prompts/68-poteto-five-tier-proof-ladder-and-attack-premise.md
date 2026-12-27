> 🌐 [简体中文版](../zh-CN/prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [Back to README](../README.md)

# 68. Poteto 5-tier proof ladder: proof-driven bugfix, evidence-only review & attack the premise

> Author: **Lauren Tan (`@poteto`)** — official skill pack: [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> Compilation source: [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631) (Nov 30, 2026 — *"22 Ready-to-Use AI Prompts Distilled from `@poteto`'s 210 Posts & 8 Essays"*, Part 5/6: Prompts `#17–#19`).

Nothing spikes an engineer's blood pressure faster than an AI confidently declaring *"I fixed it!"*—only for it to crash on the very first run. On Nov 29, 2026, `@poteto` highlighted her single highest-leverage phrase to append to prompts: **"prove it with a real run."** In her conference talk, she shared that roughly **70% of her daily AI compute goes not to generating code, but to making the agent verify its own work.**

Her open-source [`blast-radius`](https://github.com/cursor/plugins/tree/main/pstack/skills/blast-radius) skill formalizes a **5-Tier Evidence Ladder** so you compress manual line-by-line review into a 10-second verification check:

| Tier | Evidence Type | Reliability |
|---:|---|---|
| **1** | Verbal assurance (*"Looks good, should work"*) | Worthless |
| **2** | Pointing at code lines (*"See line 42, logic is right"*) | Unreliable |
| **3** | Strict type checks or formal model proofs showing bad states are impossible | Strong structural guarantee |
| **4** | Actually executed code & test suite with raw terminal output logs | Verified runtime behavior |
| **5** | Full end-to-end run along the real user path with before/after recordings or performance traces | Gold-standard proof |

---

## Copy-paste prompts (`#17–#19`)

### 17. Reproduce first, deliver a 3-piece proof package (iron law of bugfixing)

- **Direct `pstack` skills**: [`principle-prove-it-works`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-prove-it-works) · [`create-verification-skill`](https://github.com/cursor/plugins/tree/main/pstack/skills/create-verification-skill)

```
Trust only real execution results—never reason from assumptions. First run the program and reliably reproduce this bug along the real user path. Only after reproducing it may you implement a fix. The task is not done until you deliver all three pieces of proof:
1. The failing test or error output captured before the fix
2. The passing result captured after the fix
3. Before-and-after comparison recordings or real execution logs
```

---

### 18. Adversarial Code Review: verified runtime proof only ("no issues found" is valid)

- **Direct `pstack` skills**: [`interrogate`](https://github.com/cursor/plugins/tree/main/pstack/skills/interrogate) (`/interrogate`) · [`blast-radius`](https://github.com/cursor/plugins/tree/main/pstack/skills/blast-radius) (`/blast-radius`)

```
Try to break this change. Every single finding you report must include real execution proof against actual code—such as a failing test, a runnable reproduction script, or real error output. Delete every unverified speculation, including naming preferences, style nitpicks, and hypothetical future risks you did not run. If you find no real defects, state plainly that no issues were found—reporting zero issues is a completely valid outcome.
```

Explicitly stating **"reporting zero issues is a completely valid outcome"** eliminates ~80% of filler AI code review noise. Most useless review comments happen because the model feels obligated to invent complaints rather than return empty-handed.

---

### 19. Two failed fixes in a row? Stop and attack the shared premise

- **Direct `pstack` skill**: [`principle-attack-the-premise`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-attack-the-premise)

```
Two consecutive fixes built on the same line of reasoning have failed verification—stop immediately and do not write a third patch. Write down in one sentence the hidden shared premise both failed attempts assumed, then design the most direct experiment or observation to test whether that premise itself is false. Do not edit any more code until the premise is tested with real evidence.
```

This breaks the classic agent death spiral where each patch compounds the last. Two collisions with the same wall almost always mean the founding assumption is wrong.

---

## Notes & series navigation

- **Don't over-index on formal proofs alone**: `@poteto` explicitly cautions that even rigorous tools like **TLA+** only prove your code matches the rules you wrote—not that your product requirements are right. Layer architectural constraints, real end-to-end runs, and formal models for critical state machines together.
- Pairs well with [Prompt #53 (`.claude/skills/verify` end-to-end loops)](53-claude-code-2026-twelve-workflows.md) and [Prompt #58 (declarative success criteria)](58-declarative-success-criteria-naive-first-loop.md).
- **Series index**: [#64 Ambitious Targets](64-poteto-ambitious-targets-quartet.md) · [#65 Pre-Execution Alignment](65-poteto-pre-execution-alignment-and-meta-prompts.md) · [#66 Non-Coding Automation](66-poteto-non-coding-four-step-automation.md) · [#67 Code-as-Plan](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · **#68 5-Tier Proof Ladder** *(this file)* · [#69 Guardrail Pyramid & Anti-Slop](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md).

## Origin

- Methodology & skills by **Lauren Tan (`@poteto`)** — open-source skill pack: [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Compiled in Simplified Chinese by [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631), Nov 30, 2026; verbatim Chinese prompts preserved in the [Simplified Chinese edition](../zh-CN/prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md).
- Limit: Tier 5 proof requires a runnable local environment, browser/app harness, or test fixtures that the agent can actually invoke.
