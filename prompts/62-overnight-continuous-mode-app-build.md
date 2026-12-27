> 🌐 [简体中文原版](../zh-CN/prompts/62-overnight-continuous-mode-app-build.md) · [Back to README](../README.md)

# 62. Overnight continuous-mode full companion app build

> Source: [向阳乔木 (@vista8) on X](https://x.com/vista8/status/2136981197972742645) (Dec 27, 2026 · 13.8K views; originally published in Simplified Chinese).

Put **GPT-6.3 Astra / Codex continuous mode** to work while you sleep to build a complete cross-platform or companion app (such as an iPad edition of an existing macOS/iOS app) from scratch—running unattended for 8–12+ hours with clear feature-parity targets, native platform design craft, and an automated build-and-verify loop so you wake up to a complete, well-designed app.

**Real-World Field Result (Dec 27, 2026, translated from `@vista8`)**

> *"Before going to sleep last night, I turned on Codex continuous mode and asked it to build an iPad version of Sip. Woke up this morning after 12 hours and 26 minutes of cumulative runtime: the iPad app is done—not only feature-complete, the design craft is genuinely impressive too. Astra continuous mode is unbeatable."*

**Copy-paste (Overnight Continuous-Mode Cross-Platform / Companion App Build Prompt):**

```
Run in continuous mode on an isolated Git branch/worktree to build a complete <target platform, e.g. iPad / macOS / web / companion> version of <existing app name> with full feature parity and native design craft.

1. Feature Parity & Shared Core
   - Study the existing <source platform> codebase thoroughly first: map every core workflow, data model, persistence/sync mechanism, keyboard shortcut, and settings surface into a `PARITY_CHECKLIST.md`.
   - Reuse and share domain logic cleanly where appropriate; never leave stub screens, placeholder buttons, or half-wired flows.

2. Native Platform Design Bar
   - Do not just stretch the existing layout. Design specifically for <target platform> ergonomics (e.g. iPad split-view / sidebar navigation, touch targets, landscape & portrait multitasking, dark/light mode, typography hierarchy, and empty/loading/error states) so the finished app feels genuinely crafted rather than auto-ported.

3. Autonomous Build-Test-Inspect Loop
   - Work milestone by milestone, committing each verified vertical slice cleanly and updating `PARITY_CHECKLIST.md`.
   - After every major UI or feature milestone, compile cleanly, run unit/integration tests, launch in the simulator/browser, capture screenshots across key orientations/states, inspect them critically against the design bar, and fix every layout, contrast, or interaction flaw before moving on.

4. Unattended Guardrails (8–12h Overnight Run)
   - Make routine product and visual decisions yourself rather than pausing for input; log any open assumptions or taste trade-offs in `MORNING_REPORT.md`.
   - Keep iterating autonomously until every item in `PARITY_CHECKLIST.md` is implemented, tested, visually verified, and passes a clean release build—then leave a concise `MORNING_REPORT.md` covering runtime milestones, screenshots/verification proof, and any remaining polish items.
```

**Pre-Sleep Launch Checklist**

- **Isolate the workspace**: Start from a clean Git branch or worktree with all dependencies, SDKs, and simulators pre-installed so the agent doesn't burn hours debugging missing toolchains.
- **Give it real eyes**: Verify your simulator / build / screenshot command works once before you go to sleep—continuous mode's biggest leverage comes from compiling and visually inspecting its own screens.
- **Set permissions & power**: Configure auto-approval/sandbox rules for build and simulator tools, disable machine sleep (or run in cloud), and confirm quota headroom for an 8–12 hour run.

**Notes**

- Pairs directly with [Prompt 37 (Professional-grade iterative polish)](37-professional-grade-iterative-polish.md) for final visual critique and [Prompt 54 (Anti-slop taste & design decision log)](54-anti-slop-taste-decision-log.md) so `MORNING_REPORT.md` surfaces every design call made overnight.

**Origin**

- [向阳乔木 (@vista8) on X](https://x.com/vista8/status/2136981197972742645), Dec 27, 2026 — 13.8K views (12h 26m overnight GPT-6.3 Astra / Codex continuous-mode build of Sip for iPad).
- Original Chinese post preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/62-overnight-continuous-mode-app-build.md).
- Limit: long 8–12h continuous runs rely on a working local/cloud build toolchain and clear parity reference in the existing codebase.
