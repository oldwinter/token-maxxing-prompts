> 🌐 [简体中文版](../zh-CN/prompts/66-poteto-non-coding-four-step-automation.md) · [Back to README](../README.md)

# 66. Poteto 4-step non-coding daily automation sequence & social case adoption

> Author: **Lauren Tan (`@poteto`)** — official skill pack: [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> Compilation source: [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631) (Nov 30, 2026 — *"22 Ready-to-Use AI Prompts Distilled from `@poteto`'s 210 Posts & 8 Essays"*, Part 3/6: Prompts `#10–#13` + Bonus A).

`@poteto`'s most-bookmarked essay (34,000+ bookmarks) wasn't about writing code at all—it showed anyone how to hand off recurring daily work and life admin to an AI. Its core insight: **most people fail at automation because they mistake the process for the goal.**

Checking email, filling out a booking sheet, and sending confirmation messages are not the goal—the goal is ensuring every customer books smoothly with zero missed orders and minimal errors. If you immediately dictate *"Step 1 click here, Step 2 copy there,"* the AI faithfully automates your old manual detours.

The right sequence is four steps in order: **align on the goal → dump your current process without executing → extract tacit judgment one question at a time → let the AI challenge and upgrade the workflow (and script deterministic steps).**

- **Related `pstack` skills**: [`automate-me`](https://github.com/cursor/plugins/tree/main/pstack/skills/automate-me) (`/automate-me`) · [`principle-build-the-lever`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-build-the-lever) · [`poteto-mode`](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode)

---

## Copy-paste sequence (`#10–#13`, run in order)

### 10. Step 1: Reverse-interview me to define the true goal

```
I want to hand a recurring, long-term task over to you completely, but I am not yet sure how to define the exact end goal. Please interview me like a sharp assistant—ask questions until we nail down the outcome I actually want and arrive at a goal definition I am happy with.
```

---

### 11. Step 2: Dump current process (voice or text), lock execution until aligned

```
Here is how I currently handle this to reach that goal:
[Dump your real steps, apps/tools, information sources, and how you verify the output—voice dictation or rough notes are fine]

Think about how you would take full ownership of this end to end. Before doing any execution, restate the goal and the entire workflow in the simplest plain language so I can verify and correct it. Do not execute anything yet—let's align on the process first.
```

---

### 12. Step 3: One question at a time to extract tacit judgment & run dry-run simulations

```
Find the key details I forgot to mention. Interview me across four areas:
1. What criteria I actually use to make judgment calls
2. Exactly where each piece of information comes from
3. How I check whether the work was done right
4. Which situations require stopping to ask for my confirmation

Ask strictly ONE question at a time. Once you have everything, walk me through several realistic dry-run scenarios so I can give feedback; we only automate after those look solid.
```

Once you have done a task for months, dozens of micro-judgments live on autopilot (for instance: *if a client's email and booking system show conflicting times, which source do you trust? When must you pad an extra 30 minutes?*). Asking one question at a time reliably pulls that tacit knowledge out into the open.

---

### 13. Step 4: Challenge & upgrade the workflow + script deterministic steps

```
Re-examine the workflow we just aligned on against my original desired outcome. If you see a more direct or lower-effort way to get the same result, propose it directly. Also point out which repetitive manual copy-paste steps should be turned into a small deterministic script or fixed workflow so future runs are more reliable and burn fewer tokens.
```

---

## Bonus A: Adopt social media case studies into your own life & work

Whenever you scroll past a great workflow, tip, or case study on social media and aren't sure how to adapt it to your own setup, paste the full post into an AI that knows your context and append:

```
Read the post above carefully. Combining it with what you know about my work and daily life, pick out a few concrete improvements I can put into practice right away.
```

---

## Notes & series navigation

- Step 4's push to turn repetitive LLM steps into deterministic scripts mirrors [`principle-build-the-lever`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-build-the-lever) and [Prompt #6 (`Mine sessions into a reusable skill`)](06-mine-into-skill.md).
- **Series index**: [#64 Ambitious Targets](64-poteto-ambitious-targets-quartet.md) · [#65 Pre-Execution Alignment](65-poteto-pre-execution-alignment-and-meta-prompts.md) · **#66 Non-Coding Automation** *(this file)* · [#67 Code-as-Plan](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [#68 5-Tier Proof Ladder](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [#69 Guardrail Pyramid & Anti-Slop](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md).

## Origin

- Methodology & skills by **Lauren Tan (`@poteto`)** — open-source skill pack: [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Compiled in Simplified Chinese by [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631), Nov 30, 2026; verbatim Chinese prompts preserved in the [Simplified Chinese edition](../zh-CN/prompts/66-poteto-non-coding-four-step-automation.md).
- Limit: Step 3 and Bonus A work best inside an agent/chat that holds persistent memory or real context about your workflows.
