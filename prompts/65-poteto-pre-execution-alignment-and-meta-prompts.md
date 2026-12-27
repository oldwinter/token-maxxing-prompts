> 🌐 [简体中文版](../zh-CN/prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md) · [Back to README](../README.md)

# 65. Poteto pre-execution alignment & meta-prompting

> Author: **Lauren Tan (`@poteto`)** — official skill pack: [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> Compilation source: [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631) (Nov 30, 2026 — *"22 Ready-to-Use AI Prompts Distilled from `@poteto`'s 210 Posts & 8 Essays"*, Part 2/6: Prompts `#5–#9`).

If ambitious targets set your ceiling, pre-execution alignment sets your floor. Top models already out-write and out-code most humans, yet still derail constantly for two reasons: either the prompt is too vague, or the human forces their own flawed guess of the solution onto the model from turn one.

`@poteto` frames this as **managing a subordinate who is smarter than you**: instead of writing an exhaustive specification up front, make the AI restate its understanding in plain words, fill in the domain vocabulary you lack, sharpen the task to expert depth, strip away jargon, and brief you only on decisions that require your call. Every prompt below works across coding, product design, writing, and everyday work.

---

## Copy-paste prompts (`#5–#9`)

### 5. Restate my goal & real problem in your own words (anti-drift opener)

- **Direct `pstack` skill**: [`in-your-own-words`](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words) (`/in-your-own-words`)

```
Hold off on taking action. In your own plain words, restate what you think my goal is and what actual problem I am trying to solve.
```

`@poteto`'s favorite pairing is voice dictation: brain-dump messy context for ten minutes as if onboarding a new intern, then end with this prompt. It hits three targets at once—compresses raw context into a crisp problem statement, exposes immediately if the AI latched onto the wrong proxy problem, and avoids biasing a smarter model with your half-baked solution guess.

---

### 6. Teach me expert domain vocabulary & cross-field analogies (when you lack the words)

- **Direct `pstack` skill**: [`reframe`](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe) (`/reframe`)

```
I lack the professional vocabulary to describe this accurately and can only sketch the rough feel. Starting from the material I gave you:
1. List 8 to 12 domain terms that would most change how this is executed, explaining each in one plain sentence.
2. Borrow mature concepts from 2 or 3 adjacent fields that have solved similar problems, and explicitly call out where each analogy breaks down.
3. Highlight the blind spots I missed that I must care about, then rewrite my request using that expert vocabulary.
```

As `@poteto` puts it: **you can only prompt what you can imagine.** When building a game with zero music theory background—wanting handheld-chip timbres that shift seamlessly by scene plus a promo video—she admitted her vocabulary gap up front, had the AI teach her the real terms and sketch storyboards first, and immediately unlocked far stronger output.

---

### 7. Make the task deeper, not bigger (4-question expert upgrade)

- **Direct `pstack` skill**: [`sharpen`](https://github.com/cursor/plugins/tree/main/pstack/skills/sharpen) (`/sharpen`)

```
I want a deeper version of this task, not a bigger one. Before rewriting my prompt, answer four questions:
1. What is one thing a top expert in this field would do here that I did not mention at all?
2. Which raw primary source would they inspect first instead of reading someone else's secondhand summary?
3. What specific methods and tools would they use?
4. Outside of you and me, what objective evidence would prove this was done right?

After answering, rewrite the prompt directly around those four points. For any detail that can be settled by running an experiment, instruct the executor to run tests and recommend a winner from real results; leave only pure taste or preference choices for me to decide.
```

Unlike generic *"polish my prompt"* requests that bloat word count, this pulls the task toward primary sources, real methods, and objective acceptance criteria.

---

### 8. Drop the jargon — say it plainly

- **Direct `pstack` skill**: [`bro`](https://github.com/cursor/plugins/tree/main/pstack/skills/bro) (`/bro`)

```
Say what you just wrote again. Drop the jargon and stop going in circles—explain the key points concisely, like one normal human talking to another.
```

---

### 9. Executive catch-up briefing (decisions only, when juggling parallel sessions)

- **Direct `pstack` skills**: [`ketchup`](https://github.com/cursor/plugins/tree/main/pstack/skills/ketchup) (`/ketchup`) · [`ketchup-video`](https://github.com/cursor/plugins/tree/main/pstack/skills/ketchup-video)

```
Give me an executive briefing of everything that has happened since my last message. For any open item that needs my call, include enough context so I can decide from your reply alone; do not clutter the update with things you can handle yourself.
```

When running a dozen parallel sessions at once, the second sentence is the key: surface only the decisions blocked on you, not a play-by-play transcript.

---

## Notes & series navigation

- All five prompts map 1:1 to slash skills in `@poteto`'s official [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) (`/in-your-own-words`, `/reframe`, `/sharpen`, `/bro`, `/ketchup`).
- Pairs naturally with [Prompt #46 (10 high-leverage agent prompts)](46-ten-high-leverage-agent-prompts.md) for problem reframing and second-order analysis.
- **Series index**: [#64 Ambitious Targets](64-poteto-ambitious-targets-quartet.md) · **#65 Pre-Execution Alignment** *(this file)* · [#66 Non-Coding Automation](66-poteto-non-coding-four-step-automation.md) · [#67 Code-as-Plan](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [#68 5-Tier Proof Ladder](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [#69 Guardrail Pyramid & Anti-Slop](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md).

## Origin

- Methodology & skills by **Lauren Tan (`@poteto`)** — open-source skill pack: [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Compiled in Simplified Chinese by [`@double_burger_2` on X](https://x.com/double_burger_2/status/2127323678656618631), Nov 30, 2026; verbatim Chinese prompts preserved in the [Simplified Chinese edition](../zh-CN/prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md).
- Limit: general-purpose interaction prompts; quality depends on supplying real context or primary material first.
