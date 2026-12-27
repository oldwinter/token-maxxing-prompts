> 🌐 [简体中文版](../zh-CN/prompts/53-claude-code-2026-twelve-workflows.md) · [Back to README](../README.md)

# 53. Claude Code creator's 12 end-of-2026 workflows

> Source: [Boris Cherny (@bcherny, Creator of Claude Code at Anthropic) on X](https://x.com/bcherny/status/2135821781680509089) (Dec 23, 2026 · 12-part thread ending at [`2135821804933611812`](https://x.com/bcherny/status/2135821804933611812) · 12.71M views · 82,816 likes · 170,641 bookmarks).

Boris Cherny's end-of-2026 playbook for how he actually runs Claude Code day to day—shifting from juggling local terminal tabs and micro-managed step-by-step instructions to cloud-native Projects, auto mode, nested `.claude/skills/verify` loops, weekly routines, repo-level principles (`PRODUCT.md` / `DESIGN.md` / `SECURITY.md`), hard numerical optimization targets, and ambitious outcome-level asks.

**The 12 Workflows (Distilled from the Verbatim Thread)**

1. **95% Projects + 5% Slack Tag**: Stop babysitting terminal tabs and git worktrees. Run a few Projects in the Claude desktop app with big goals (e.g., *"build a local egress proxy"*), letting Claude orchestrate subagents and bubble up only when blocked; use Tag in Slack for quick jobs.
2. **Run everything in the cloud**: Move long-running coding off your laptop so tasks run unattended for hours, days, or weeks without burning local RAM/CPU on parallel `tsc` runs; keep local sessions strictly for machine-local debugging.
3. **Use auto mode everywhere**: Let a second Claude approve routine commands automatically instead of clicking "yes" all day. When auto mode blocks a safe command, tune it once via `/permissions`.
4. **Give Claude a way to check its work (`.claude/skills/verify`)**: The single highest-leverage habit—wire up end-to-end verification (iOS simulator, Chrome extension, Docker service) inside nested `.claude/skills/verify` skills so Claude spots bugs, edge cases, and visual flaws on its own.
5. **Use scheduled routines for recurring maintenance**: Schedule weekly unattended runs for deleting dead code, fuzzing crashes, inlining shipped experiments, fixing flaky tests, optimizing CI speed, reducing bundle size, and keeping docs current.
6. **Give high-level outcome prompts, not prescriptive recipes**: Modern models perform better when delegated outcomes like a strong coworker instead of rigid step-by-step checklists:
   - **Bad prompt (verbatim)**: `"audit every unit test in tests/unit/ and run them 5 times to find flaky tests. record results in results.txt. then start a new agent to check each result. then give me the list so I can confirm and tell you which tests to fix."`
   - **Good prompt (verbatim)**: `"fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."`
7. **Connect real work MCPs**: Whenever Claude misses the big picture, ask what context it lacked and connect those tools via MCP (GitHub, Datadog, Slack, BigQuery, Google Docs) so it sees what you see.
8. **Document product, design, and security principles in the repo**: Maintain `docs/PRODUCT.md`, `docs/DESIGN.md`, and `docs/SECURITY.md`. Explicit threat models are especially valuable—without them, Claude assumes the worst and becomes overly conservative.
9. **Automate code review, stewarding, and approvals**: Let Claude handle thorough code review, test/build stewarding, and PR approvals in CI or via `/code-review medium` (or `low` for fast/cheap passes).
10. **Optimize everything against hard numerical targets**: Combine `#4` (end-to-end verification) with explicit numeric thresholds so Claude profiles and iterates until it hits the bar:
    - `"optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly"`
    - `"make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that"`
11. **Ask for interactive explanatory artifacts and videos**: When entering an unfamiliar codebase or reviewing a complex system, have Claude generate interactive explainer artifacts and walkthrough videos (like pairing at a whiteboard) and attach them to code reviews.
12. **Ask for things you think are "too hard"**: Models like Opus 5.6 handle far bigger scopes than Opus 4. Instead of fixing one test, fix all tests and keep them fixed; instead of fixing one bug, monitor the feedback queue and fix/verify every bug; instead of building a slice, have it design and build the whole system while surfacing key architectural decisions.

**Copy-paste (Ready-to-Run Prompts from the Thread):**

### 1. Outcome-Driven Weekly Maintenance & Optimization Prompts (Verbatim)

```
fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly.
```

```
optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly
```

```
make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that
```

### 2. Repo Readiness Setup Prompt (Apply Workflows #4, #5, #8 to Your Repo)

```
Audit this repository and set up the core foundations for autonomous Claude Code workflows:

1. Create or upgrade nested `.claude/skills/verify` skills for every major app/service so an agent can build, run, and verify changes end-to-end (browser, simulator, API, or Docker) without manual hand-holding.
2. Draft concise, high-signal `docs/PRODUCT.md`, `docs/DESIGN.md`, and `docs/SECURITY.md` grounded in the real codebase and git history—especially a clear threat model so agents know what security risks actually matter and stop being overly conservative on low-risk changes.
3. Propose a concrete set of weekly scheduled routines (dead code deletion, flaky test root-cause fixes, CI speed tuning, bundle size reduction, doc drift fixes) with explicit verification criteria and numeric targets where possible.

Present the proposed files and routine specs for my review before merging.
```

**Notes**

- The shift in Workflow #6 (*outcome over step-by-step choreography*) directly pairs with [Prompt 55](55-prune-agent-rules-and-skills-codeword-verify.md) (pruning outdated micro-management rules) and [Prompt 58](58-declarative-success-criteria-naive-first-loop.md) (Karpathy's declarative success criteria).
- Workflow #12 (*ask for things you think are too hard*) echoes [Prompt 28 (Be delusional)](28-be-delusional.md)—re-testing the frontier every few months as stronger models ship.

**Origin**

- [Boris Cherny (@bcherny) 12-part thread on X](https://x.com/bcherny/status/2135821781680509089) through [`2135821804933611812`](https://x.com/bcherny/status/2135821804933611812), Dec 23, 2026 — 12.71M views, 82,816 likes, 170,641 bookmarks.
- Verbatim quotes preserved from the Dec 23, 2026 thread; the Repo Readiness Setup Prompt is a runnable synthesis of Workflows #4, #5, and #8.
- Limit: some features (Projects, Slack Tag, cloud routines, built-in iOS simulator, `/code-review`) are specific to Claude Code's late-2026 product surface, though the underlying patterns generalize to Codex and other coding agents.
