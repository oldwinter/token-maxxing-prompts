> 🌐 [简体中文原版](../zh-CN/prompts/47-ux-and-motion-audit.md) · [Back to README](../README.md)

# 47. Product UX (8 principles) and Apple-grade motion audit

> Source: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2125110224143171669) (Nov 24, 2026 · 239K views · 2,633 likes · 3,870 bookmarks; originally published in Simplified Chinese).

Two end-to-end polish prompts for consumer-grade software quality: the first audits your entire product against 8 ruthless UX principles ("keep complexity in the system, never on the user"), and the second audits every UI **state transition**—rather than listing components—to achieve restrained, interruptible, full-frame Apple-grade motion, combining Gemini as UX/copy advisor and GPT/Codex as pre-merge reviewer.

**Copy-paste (English translation of both Chinese originals):**

### Prompt 1 — Product UX Audit (8 Principles)

```
1. Complexity belongs in our system, never on the user—user experience comes above everything else.
Audit our entire project against this principle, and bring in Gemini as our product, copy, and interaction advisor. Focus specifically on:
- Whatever the system can infer, never ask the user to decide
- Whatever is not useful right now should not appear
- Whatever can be done for the user, do it automatically
- The same concept must behave and look the same everywhere
- Every press gets immediate feedback; pressing again can cleanly undo/retract
- Never interrupt what the user is currently doing
- Frequent actions should be effortless; destructive actions that can lose data should be hard to trigger by accident
- The interface should explain itself without needing manuals
Then fix everything directly, test the product hands-on yourself to verify every change, have GPT review it, and merge and ship once clean.
```

### Prompt 2 — Apple-Grade Motion Audit (By State Transitions)

```
2. Elevate the project's motion design as a whole to Apple's level of delicacy and fluidity. Audit the entire project yourself while bringing in Gemini as our design, copy, and interaction advisor, then implement the improvements directly.

How to find every spot: do not enumerate by component—search by "state transition." Whenever anything on screen changes state—appearing, disappearing, moving, resizing, swapping content, switching icons, numbers ticking, pressing, hovering, loading, completing, or erroring—ask one question: can the user understand what just happened? Did it snap abruptly, or does it arrive and leave with clear visual continuity? Following this thread, everything from full page transitions down to a single icon, number, or checkmark is in scope.

Standards for great motion:
- Motion explains what happened—where something came from, where it is going, and what it relates to—rather than acting as decoration.
- One cohesive language across the whole project: use consistent curves and timing for the same class of transition, unify what already exists, and never invent one-off physics per screen.
- Restraint: fast, light, and never stealing focus; actions users perform repeatedly must be even faster—better too little motion than distracting motion.
- Responsive and interruptible: dragging and resizing track the pointer directly, and triggering a new action mid-animation transitions smoothly from the current state.
- Zero performance tax: animate only what is necessary, keep locked full frame rates even inside long scrollable views, and measure it yourself before shipping.
- Introduce no regressions: no jitter, flicker, layout reflow, or overflow, and strictly respect the OS "Reduce Motion" setting.
- Must hold up across mobile, narrow windows, wide screens, and both light and dark themes.

When finished, have GPT review the changes, then merge and ship.
```

**Notes**

- The key insight in Prompt 2 is **auditing by state transitions rather than component lists**: component checklists miss micro-transitions (number ticks, inline error reveals, icon swaps, loading-to-loaded handoffs) where jarring snaps actually break perceived polish.
- Both prompts assume a three-model setup (see [Prompt 49](49-three-model-orchestration-claudemd.md)): primary coding agent executes and hands-on verifies, Gemini advises on copy/UX/interaction, and GPT/Codex reviews before merge. If you only run a single agent, substitute a fresh review subagent and require a real browser/device walkthrough before merging.
- Pairs well with [Prompt 37 (Professional-grade iterative polish)](37-professional-grade-iterative-polish.md) and [Prompt 16 (Customer journey testing)](16-customer-journey-testing.md).

**Origin**

- [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2125110224143171669), Nov 24, 2026 — 239K views, 2,633 likes, 3,870 bookmarks.
- Both original Chinese prompts preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/47-ux-and-motion-audit.md).
- Limit: not yet run and measured by this repo. Open a PR with your result.
