> 🌐 [简体中文版](../zh-CN/prompts/59-overnight-persona-dogfood-loop.md) · [Back to README](../README.md)

# 59. Overnight persona-driven `/dogfood` loop

> Source: [Kieran Klaassen (@kieranklaassen, Every / Compound Engineering) on X](https://x.com/kieranklaassen/status/2059378058822635918) (May 26, 2026 · 17.4K views · 141 bookmarks).

Set an overnight goal in Codex or Claude Code to relentlessly **dogfood** your feature, idea, or entire app like real users—loading your user personas, product strategy docs, and live running app to kick the tires from every angle, fix real friction, verify every improvement end-to-end, and compound what it learns into durable docs and tests before morning.

**Author's Original Framing (Verbatim)**

> *"You can set a goal in Codex or Claude Code overnight and say to dogfood your feature, your idea, your app everything, or a specific part. It will just keep going and figuring out what can be improved. Like, it were a real person. It loads from your personas, from your strategy docs, from everything, and tries to kick the tires from every angle."*

**Copy-paste (Overnight Compound Engineering `/dogfood` Prompt):**

```
Run an overnight, persona-driven `/dogfood` loop on <feature / specific flow / entire app> in an isolated Git branch/worktree, following the Compound Engineering cycle (`Plan → Work → Review → Compound`).

1. Load Real Context First
   - Read our product strategy docs, design guidelines, user personas (e.g. `docs/PRODUCT.md`, `docs/DESIGN.md`, persona files, recent user feedback/issues), and launch the live app locally with a browser/simulator tool so you can actually use it like a real person.

2. Kick the Tires from Every Persona & Angle
   - For each persona and core job-to-be-done, walk through the real app end-to-end—onboarding, happy path, empty states, slow/failed networks, edge inputs, mobile/narrow viewports, keyboard navigation, and confusing copy.
   - Do not stop at surface bugs: note anything that feels awkward, slow, inconsistent with our strategy docs, or below a real user's expectations.

3. Plan → Work → Review → Compound (Loop Overnight)
   - **Plan**: Rank the highest-impact friction points and pick one focused improvement at a time.
   - **Work**: Implement the fix cleanly on the branch, keeping each logical improvement in its own commit.
   - **Review**: Re-run the live persona journey end-to-end (with screenshots/console/network checks and automated tests) to prove the fix actually improved the experience without regressions.
   - **Compound**: After each verified fix, update regression tests, persona checklists, or `docs/` rules so the same class of UX/product bug never slips back in.

4. Morning Handoff
   - Keep looping autonomously overnight without pausing to ask for permission. Skip breaking product pivots or irreversible schema changes—log them under "Needs Product Decision" instead.
   - By morning, leave a clean PR/branch summary with: personas tested, ranked improvements shipped (commit-by-commit with before/after evidence), newly compounded tests/rules, and open product calls.
```

**Notes**

- **Why personas + strategy docs change the quality of dogfooding**: Without personas and strategy docs, an agent mainly hunts JavaScript console errors. Grounding the loop in who your users are and what the product promises pushes it to catch real workflow dead-ends, misleading labels, and missing states.
- **How this differs from [Prompt 16 (Customer journey testing)](16-customer-journey-testing.md)**: Prompt 16 runs a single scripted pass over persona journeys; this prompt runs a continuous overnight **Compound Engineering** loop (`Plan → Work → Review → Compound`) that keeps iterating until morning and compounds every lesson back into your repo's tests and docs.
- Pairs well with [Prompt 47 (Product UX & motion audit)](47-ux-and-motion-audit.md) and [Prompt 53 (`.claude/skills/verify` + `docs/PRODUCT.md`)](53-claude-code-2026-twelve-workflows.md).

**Origin**

- [Kieran Klaassen (@kieranklaassen) on X](https://x.com/kieranklaassen/status/2059378058822635918), May 26, 2026 — 17.4K views, 141 bookmarks.
- Verbatim quote preserved from Kieran's post; expanded into a runnable overnight `/dogfood` prompt structured around Every's Compound Engineering loop (`Plan → Work → Review → Compound`).
- Limit: requires a runnable local/staging app and a browser or simulator tool so the agent truly interacts with the product rather than reading static JSX/HTML.
