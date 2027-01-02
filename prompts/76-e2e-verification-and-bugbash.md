> 🌐 [简体中文版](../zh-CN/prompts/76-e2e-verification-and-bugbash.md) · [Back to README](../README.md)

# 76. Self-verifying app setup & autonomous Bug Bash with e2e

> Source: [e2e-inc/e2e](https://github.com/e2e-inc/e2e) (`e2e@0.26.1+` · official [`e2e`](https://github.com/e2e-inc/e2e/blob/main/skills/e2e/SKILL.md) & [`create-verification-skill`](https://github.com/e2e-inc/e2e/blob/main/skills/create-verification-skill/SKILL.md) skills and bundled docs · original repo-curated prompt).

Spend leftover tokens turning any Web, Electron, Desktop, or Mobile repository into a **self-verifying project** powered by [`e2e-inc/e2e`](https://github.com/e2e-inc/e2e) — wiring a zero-model deterministic CI gate (`--strict-cache`), local `@e2e-dev/acp` agentic self-healing & exploration, a project-local `.agents/skills/verify-<app>/` verification Skill, an autonomous `e2e explore` Bug Bash that turns every confirmed bug into a deterministic `bugbash`-tagged repro test, and a repeatable upgrade/refresh hook.

**Default Dual-Mode Architecture**

| Mode | Where it runs | How it drives the app | Model / API keys required |
|---|---|---|---|
| **Deterministic CI gate** | CI & PR merge checks (`CI=1 npx --no-install e2e run --strict-cache`) | Exact Locators + `expect()` assertions, plus committed `.e2e/cache/*.replay.yaml` recordings for `agent.act` steps | **Zero** — `agent.act` replays whole or fails fast (`REPLAY_STALE` / `REPLAY_MISSING`, exit 2, no retry) |
| **Local agentic self-healing & explore** | Developer machine (`npx --no-install e2e run` / `e2e explore` / `e2e mcp`) | `@e2e-dev/acp` (`antigravity()`, `codex()`, `claudeCode()`, `devin()`) or user-chosen subscription/local/API provider | **Local login or chosen provider** — self-heals drifted `agent.act` steps in `read-write` cache mode and powers `e2e explore` Bug Bashes |

---

## Copy-paste prompts

### 1. Main Prompt — Turn This Repo into a Self-Verifying `e2e` Project & Run an Autonomous Bug Bash

```
Turn this repository into a self-verifying project using `e2e-inc/e2e` (`e2e@0.26.1+`) on an isolated Git branch/worktree. Work end-to-end with real runtime proof, following the exact phases and guardrails below.

Use the repository's package manager runner throughout (`npx --no-install e2e`, `pnpm exec e2e`, `yarn exec -- e2e`, or `bunx --no-install e2e` once `e2e` is installed). Never guess `e2e` APIs, config keys, or CLI flags from memory—once `e2e` is installed, verify against the version-matched bundled docs in `node_modules/e2e/docs/` and `node_modules/e2e/skills/e2e/SKILL.md`.

### Phase 1: Inspect & Guardrail First (Before Installing or Editing Anything)

1. **Detect the drivable surface:** Inspect the repo to identify its primary UI or HTTP API surface and matching `e2e` engine:
   - Web UI or HTTP API → `@e2e-dev/web`
   - Electron app → `@e2e-dev/electron` (experimental)
   - Native macOS 13+ / Windows 10+ x64 desktop app → `@e2e-dev/desktop` (experimental)
   - iOS / Android app → `@e2e-dev/mobile`
   - **Hard stop:** If this repository has no drivable UI/app surface (for example, a pure CLI, library, or batch job), stop immediately without writing any files and report why.
2. **Preserve existing test runners side-by-side:** Inspect `package.json`, CI workflows, and existing test suites (Playwright, Cypress, Vitest, Jest, etc.). Keep every existing runner installed and green alongside `e2e`—never delete or break existing tests. Reuse existing locators, seed scripts, and auth helpers where available (if migrating slices later, consult `node_modules/e2e/docs/migrate/<runner>.mdx` or `@e2e-dev/core`).
3. **Version-pinning rules:**
   - Pin **exact versions (no `^`)** in `package.json` for experimental engines (`@e2e-dev/electron`, `@e2e-dev/desktop`) and note the pinned version and release-notes check.
   - For fresh installs of `@e2e-dev/web` or `@e2e-dev/mobile`, omit the version specifier so npm/pnpm/bun resolves the compatible release (engine packages are versioned independently of `e2e`; if `@e2e-dev/core` is explicitly installed, keep its version identical to `e2e`).
4. **Confirm provider & model mode before writing config:**
   - Honor any provider mode I already stated (including Locators-only). Otherwise reuse any existing `e2e.config.*` provider.
   - If none is configured yet, **stop and ask me** which mode to wire for local agent steps before running `e2e init`, editing `e2e.config.ts`, or writing agent tests:
     - Recommended default: `@e2e-dev/acp` via my local coding agent (`Antigravity` / `Codex` with `@agentclientprotocol/codex-acp` / `Claude Code` with `@agentclientprotocol/claude-agent-acp` / `Devin`)
     - Subscription login (`e2e login openai` / `github-copilot` / `opencode-console` / `spacexsi`)
     - Local model or API provider
     - Locators-only (no model)
   - Never ask for or hardcode plaintext secrets. Put credentials/tokens in `e2e.config.ts` under `credentials` / `secrets` sourced strictly from `E2E_SECRET_*` / `E2E_USER_*` env vars, and target local or preview builds with synthetic test data only (never mutate production, spend money, or message real users).

### Phase 2: Implement the Default Dual-Mode Architecture

1. **Install & configure `e2e.config.ts`:**
   - Configure `services` with `server()` (fixed `port`, `readyPath`, and `reuseExisting: true` when safe for local dev; note CI ignores `reuseExisting`) and pass the app to the engine (`web({ app: { service } })`, `electron({ app: { appPath } })`, `desktop({ app: { appPath | bundleId } })`, or `mobile({ platform, app: { bundleId } })`).
   - Install the `e2e` skill (`npx skills add e2e-inc/e2e` or verify `node_modules/e2e/skills/e2e/SKILL.md` is referenced) and register `e2e mcp` if missing.
   - Run `e2e doctor` (for Electron/Desktop/Mobile) and `e2e list` to verify environment and config cleanly.
2. **Deterministic zero-model CI gate (`--strict-cache`):**
   - Write an agent-free smoke test (`tests/smoke.e2e.ts`) and core user-journey tests following arrange → act → assert (start every UI test with `app.open()` or `screen.navigate()`, wrap dynamic inputs in `unique()`, use `test.extend` fixtures with `try`/`finally` for cleanup, target the second visible item on list mutations, and never sleep).
   - For CI without model keys, combine deterministic Locators + `expect()` assertions with recorded `agent.act` steps. Avoid uncached `agent.assert` in zero-key CI jobs (strict cache enforces replay on `agent.act`, while uncached `agent.assert` still calls a judge).
   - Configure `.gitignore` so active `.replay.yaml` recordings are committed while transient `.e2e/` outputs and Bug Bash runs stay ignored:
       .e2e/*
       !.e2e/cache/
       .e2e/cache/*
       !.e2e/cache/*.replay.yaml
   - Inspect every generated `.replay.yaml` diff before committing to ensure no sensitive data is captured.
   - Add or update a CI step that runs `CI=1 <runner> e2e run --strict-cache --exclude-tag bugbash` (plus `xvfb-run --auto-servernum` for Linux Electron CI), sets `E2E_TELEMETRY_DISABLED=1` if desired, and uploads `.e2e/` artifacts (`if: always()`).
3. **Local agentic self-healing & exploration:**
   - Wire `@e2e-dev/acp` (`antigravity()`, `codex()`, `claudeCode()`, etc.) or my chosen provider into `agents.default` (and `agents.explorer` with domain vocabulary / known-issues context if helpful) so local runs execute in `read-write` cache mode: drifted `agent.act` steps self-heal locally and refresh `.replay.yaml`, and `e2e explore` works out of the box.
   - After recording or healing any `agent.act` step locally, run that test once with `--no-cache` to prove the agent still reaches the goal from scratch without relying on stale cache.

### Phase 3: Generate Project-Local Verification Skill (`.agents/skills/verify-<app>/`)

Follow `e2e-inc/e2e`'s `create-verification-skill` pattern to generate `.agents/skills/verify-<app>/` (lowercase `<app>` from repo/package name; if `.claude/skills/` exists, add a relative symlink `.claude/skills/verify-<app>` -> `../../.agents/skills/verify-<app>`). Fill every section with concrete repo facts and zero placeholders:

1. **`.agents/skills/verify-<app>/SKILL.md`** (with YAML frontmatter `name: verify-<app>` and a concrete `description` naming the app, surface, and trigger):
   - **Read first:** pointer to the installed `e2e` skill, `node_modules/e2e/docs/`, `e2e.config.*`, and tests glob.
   - **Launch:** exact build/start/readiness path (`server()` service or manual dev command), required ports, env vars, seed accounts, and multi-instance isolation rules.
   - **Doctor:** read-only health check (`<runner> e2e list` + model-free `tests/smoke.e2e.ts`, including saved session restore for authenticated apps).
   - **Drive:** when to use live `e2e mcp` (`open_session`, `observe`, `run_code`, `locate`, `open_session {test}`) vs scripted tests under `tests/`, naming credentials, sessions, and stable Locator conventions.
   - **Evidence:** `.e2e/report.json`, `.e2e/results/<test>/trace.md` (`--trace on`, `--video`), named screenshots, `--output .e2e/proof/<name>` so later runs never overwrite proof, and side-effect store checks (DB rows, files, logs).
   - **Explore / Bug Bash:** how to run `<runner> e2e explore` from `features/` charters, local limitations, personas, `.e2e/bugbash/` output path, and confirming findings with failing repro tests tagged `bugbash`.
   - **Cleanup:** stop only processes you started, remove scratch data, and never delete proof artifacts.
2. **`.agents/skills/verify-<app>/features/`:**
   - `features/README.md`: table of `Feature | Route | Test File | Status (tested | untested)`.
   - Top 3–5 primary user-facing feature docs (`features/<feature>.md`), each containing: `## Sub-features`, `## How to get to it (user POV)`, `## Driving it with e2e`, `## Proof`, `## Charters` (`slug|target|agent|one-sentence explore goal`, noting `--session` if signed in), and `## Gotchas`.

### Phase 4: Autonomous Bug Bash (`e2e explore`) & Double-Pass Proof

1. **Plan charters per persona & feature:** Draft 5–10 concise one-sentence charters covering primary features across postures: first-time user, numbers & copy, edge inputs, state after reload, error paths, and responsive/window states.
2. **Run `e2e explore` (when a model/ACP provider is configured):**
   - Verify multi-explorer concurrency first (shared `server()` with fixed port + `reuseExisting: true`, or one target per simulator/emulator on mobile).
   - Run `<runner> e2e explore '<charter>' --target <target> --agent <agent> --output .e2e/bugbash/<slug>` (plus `--session <name>` if needed; cap steps with `--max-steps` if budgeting tokens). If I selected Locators-only, skip exploration and explicitly record it as unproven.
3. **Triage & convert confirmed bugs into `bugbash` repro tests:**
   - Merge all charter findings and discard false positives (explorer limits, local env quirks, intended design, seed data) with reasons.
   - For every remaining candidate defect, write a deterministic repro test tagged `bugbash` (e.g. `{ tags: ['bugbash'] }`) and run it. **Report a finding as a confirmed bug only if its repro test actually fails on the reported defect.**
   - Keep unfixed `bugbash` tests excluded from the merge-gating CI run via `--exclude-tag bugbash`; once a bug is fixed, remove the `bugbash` tag so the test becomes a permanent regression test.
4. **Prove determinism twice consecutively:**
   - Run `<runner> e2e list` and confirm exit code `0`.
   - Run `CI=1 <runner> e2e run --strict-cache --exclude-tag bugbash` **twice in a row** and confirm both runs exit `0` with zero model calls, zero flakiness, and zero cross-test state leaks.
   - Run one mapped feature test and confirm existing test suites (Playwright/Vitest/etc.) still pass untouched.
5. **Cleanup without losing proof:** Stop only temporary processes you started and remove scratch data, while preserving `.e2e/proof/` and Bug Bash proof artifacts (note that screenshots/videos are not masked—warn me if any artifact could contain sensitive data before sharing).

### Final Handoff

Open no merge automatically. Deliver a concise summary listing:
- Detected surface, pinned package versions, and chosen dual-mode provider config
- Files created/updated (`e2e.config.ts`, tests, `.e2e/cache/*.replay.yaml`, CI config, `.agents/skills/verify-<app>/`)
- Exact double-pass proof output (`e2e list` + 2× `CI=1 e2e run --strict-cache --exclude-tag bugbash`) and existing suite status
- Bug Bash report in order: confirmed bugs (with failing `bugbash` repro test paths & evidence), production risks unverifiable locally, rejected findings by reason, and warnings
```

---

### 2. Periodic Maintenance Hook — Upgrade `e2e` & Refresh `verify-<app>`

Paste this whenever a new `e2e` release ships or your app's routes, auth flows, or features drift:

```
Run periodic `e2e` maintenance on this repository in an isolated branch/worktree:

1. **Check workspace & preview upgrade:** Run `git status` (stop and ask if dirty), then run `<runner> e2e upgrade --dry-run`. If `@e2e-dev/electron` or `@e2e-dev/desktop` are pinned to exact versions, inspect the `e2e-inc/e2e` release notes first before bumping them.
2. **Apply upgrade & read bundled migration guide:** Run `<runner> e2e upgrade` (keeping `e2e` and `@e2e-dev/core` on the exact same version), then read `node_modules/e2e/docs/upgrading.mdx` and `node_modules/e2e/docs/reference/`—never guess changed APIs.
3. **Fix config, tests, and silent behavioral changes:**
   - Run `<runner> e2e list` and resolve every `INVALID_CONFIG` / `COLLECTION_ERROR` plus TypeScript type checks (`tsc --noEmit` if configured).
   - Manually audit every item under "Changes that still compile" in `node_modules/e2e/docs/upgrading.mdx` (e.g., `context.waitForScreen()`, `app.open({ restart: true })`, `DOMContentLoaded` waits, Fetch `Headers`).
4. **Refresh replay cache & prove `--strict-cache`:** Because re-recording `.replay.yaml` calls the model, **ask me before running without `--strict-cache`**. Once approved, refresh stale recordings locally, remove obsolete `.json` recordings if any, review `.replay.yaml` diffs, and prove `CI=1 <runner> e2e run --strict-cache --exclude-tag bugbash` passes twice consecutively.
5. **Sync `.agents/skills/verify-<app>/` against route & feature drift:** Diff recent app route/UI changes (and optionally run `<runner> e2e explore --changed-since origin/main --max-steps 4` locally) to update drifted commands, selectors, `features/README.md`, and explore charters, then re-run **Doctor** (`e2e list` + `tests/smoke.e2e.ts`) and **Cleanup** while keeping proof artifacts intact.
```

---

## Notes

- **Why Dual-Mode beats pure LLM-in-CI or pure brittle selectors**: Running LLMs on every PR burns tokens, leaks API keys into untrusted workflows, and introduces variance. Committing `.e2e/cache/*.replay.yaml` and gating CI with `--strict-cache` gives you deterministic, zero-key, zero-model CI speed—while keeping local `@e2e-dev/acp` self-healing and `e2e explore` one command away when the UI legitimately changes.
- **Keep `agent.assert` out of zero-key CI**: Per `e2e`'s caching docs, `--strict-cache` applies to `agent.act`, whereas an `agent.assert` without a matching screen recording still calls the judge model. Pair cached `agent.act` steps with exact `expect()` Locator assertions for strictly zero-model CI.
- **How this connects to other prompts in this repo**:
  - Turns [Prompt 53 (`.claude/skills/verify`)](53-claude-code-2026-twelve-workflows.md) and [Prompt 68 (5-tier proof ladder)](68-poteto-five-tier-proof-ladder-and-attack-premise.md) into a concrete, cross-platform verification stack (`create-verification-skill` in `e2e-inc/e2e` is directly adapted from `@poteto`'s `pstack`).
  - Complements [Prompt 56 (multi-device home test fleet)](56-multi-device-home-agent-test-fleet.md) for physical macOS/Windows/iOS runners and [Prompt 59 (overnight persona `/dogfood` loop)](59-overnight-persona-dogfood-loop.md) for ongoing product exploration.

## Origin

- Grounded in [`e2e-inc/e2e`](https://github.com/e2e-inc/e2e) (`e2e@0.26.1+`), its bundled `docs/` (`cache.mdx`, `ci.mdx`, `explore.mdx`, `subscriptions.mdx`, `upgrading.mdx`, `electron.mdx`, `desktop.mdx`, `coding-agents.mdx`), and official skills (`skills/e2e/SKILL.md` and `skills/create-verification-skill/SKILL.md`).
- Authored as a repo-curated token-maxxing workflow for `oldwinter/token-maxxing-prompts` (with Simplified Chinese edition at [`zh-CN/prompts/76-e2e-verification-and-bugbash.md`](../zh-CN/prompts/76-e2e-verification-and-bugbash.md)).
- Limit: Requires Node 24.8+ (or Node 22.22.3+ / Bun 1.4.3+ for web) and a drivable UI/HTTP surface; `@e2e-dev/electron` and `@e2e-dev/desktop` are experimental and require exact version pinning; `@e2e-dev/desktop` supports macOS 13+ (Accessibility + Screen Recording permissions) and Windows 10+ x64 signed-in desktop sessions.
