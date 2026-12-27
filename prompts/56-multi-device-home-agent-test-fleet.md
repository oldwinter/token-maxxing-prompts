> 🌐 [简体中文原版](../zh-CN/prompts/56-multi-device-home-agent-test-fleet.md) · [Back to README](../README.md)

# 56. Multi-device home AI agent test fleet & lockfile unattended CI/QA

> Source: [Tw93 (@HiTw93) on X](https://x.com/HiTw93/status/2122266871827398881) (Nov 16, 2026 · 61K views · 779 likes · 702 bookmarks; originally published in Simplified Chinese).

Build a dedicated, 24/7 home multi-device hardware lab for autonomous coding agents—separating your daily build Mac from always-on macOS, iOS, Windows ARM/x64, and Linux test machines so agents can run real GUI E2E tests and self-hosted CI without hijacking your cursor, burning cloud macOS runner bills, or colliding on the same display.

**Architecture Pattern (Distilled from Tw93's Live Setup)**

- **Physical separation of dev vs. test hardware**: Keep your primary Mac exclusively for coding and orchestration; offload all 24/7 mouse/focus/GUI testing and packaging onto dedicated idle devices:
  - Always-on secondary Mac (e.g., M2 Pro) hosting macOS GUI E2E and self-hosted CI runners.
  - Tethered physical iPhone (e.g., iPhone SE3 via WebDriverAgent) for real iOS touch/layout verification.
  - Parallels Windows 11 ARM VM for rapid cross-platform checks.
  - Real x64 Windows laptop (e.g., ThinkPad) to catch issues VMs miss: SmartScreen, Windows Defender false positives, fractional DPI scaling, and battery/power behavior.
  - Linux VM / Debian NAS for GNU vs. BSD CLI differences and `.deb` / `.rpm` packaging verification.
- **Structured GUI perception before screenshots**: Drive native desktop UI through a lightweight accessibility-tree CLI (`ax tree <pid>`) paired with native `CGEvent` input synthesis so agents read UI state as compact text context—falling back to screenshots only when stuck.
- **Zero-waste self-hosted CI**: Replace expensive cloud macOS runners with your home self-hosted runner, fronted by a fast Ubuntu pre-check job that detects already-tested commits and skips redundant macOS runs.
- **Collision-free screen scheduling via atomic lockfiles**: Prevent CI jobs and multiple concurrent agents from fighting over the same desktop session using atomic `noclobber` busy-lockfiles (`set -o noclobber`) containing the project tag, owner, retry backoff, and stale-lock timeout, combined with agent-to-agent scheduling negotiation.

**Copy-paste (Architecture & Setup Prompt — English Translation):**

```
Design and scaffold a dedicated multi-device local/home AI Agent test fleet and unattended self-hosted CI/QA harness for my projects so coding agents can verify macOS, iOS, Windows, and Linux builds end-to-end without ever stealing focus or cursor control on my primary development machine.

Please produce an architecture plan and working automation scripts covering these 5 pillars:

1. Device Topology & Role Separation
   - Keep my primary Mac strictly as the build/orchestration workstation; move all mouse, keyboard focus, and GUI E2E execution onto dedicated 24/7 test targets (e.g., secondary Mac, USB-tethered iPhone via WebDriverAgent, Windows ARM VM, real x64 Windows machine for SmartScreen/Defender/DPI/battery checks, and Linux VM / Debian NAS for GNU vs. BSD tooling and `.deb`/`.rpm` verification).
   - Provide clean SSH / Tailscale inventory config and health-check scripts for every node.

2. Text-First Native GUI Automation CLI
   - Design or wrap a lightweight CLI that dumps the target app's accessibility tree (`ax tree <pid>`) into concise structured text and injects input via native `CGEvent` (macOS) / UI Automation (Windows) rather than blind coordinate clicking.
   - Define a clear escalation rule: read accessibility tree first for low-token speed, and fall back to screenshots only when an element is missing or visually stuck.

3. Cost-Saving Self-Hosted CI + Pre-Check Gate
   - Set up self-hosted GitHub Actions (or equivalent) runners on the dedicated test nodes to replace pricey cloud macOS runners.
   - Add a fast, cheap Ubuntu pre-check job that skips redundant GUI/macOS runs for docs-only or already-tested commits.

4. Atomic `noclobber` Screen Lockfile & Multi-Agent Arbitration
   - Implement a shell/CLI lock manager using atomic `noclobber` busy-lockfiles so CI runs and multiple coding agents never collide on the same GUI display.
   - Every lockfile must record the project tag, holder ID, timestamp, and timeout; include retry-with-backoff, automatic stale-lock recovery, and a lightweight queue/status command so agents can negotiate turn-taking instead of aborting.

5. End-to-End Verification Runbook
   - Provide a single smoke-test command per platform that proves SSH reachability, lock acquisition/release, GUI tree inspection, and artifact collection work unattended.

Start by inspecting my current CI workflows and target platforms, propose the exact layout and scripts, and wait for my confirmation before modifying any machine configuration.
```

**Notes**

- **Why real x64 Windows hardware matters**: ARM VMs are fast for smoke tests, but real-world desktop shipping bugs—SmartScreen reputation warnings, Windows Defender quarantine, 125%/150% fractional DPI glitches, and sleep/battery wake issues—only surface reliably on bare-metal x64 Windows.
- **Why accessibility trees beat pure vision loops**: Passing `ax tree <pid>` text costs a fraction of the tokens of full-resolution screenshots, executes deterministically, and avoids flaky coordinate math, while screenshots remain available as a fallback when custom canvases or WebViews obscure the tree.
- Pairs well with [Prompt 33 (Make your CI faster and cheaper)](33-faster-ci.md) and [Prompt 53 (Claude Code's 12 workflows — `#4` verify skills)](53-claude-code-2026-twelve-workflows.md).

**Origin**

- [Tw93 (@HiTw93) on X](https://x.com/HiTw93/status/2122266871827398881), Nov 16, 2026 — 61K views, 779 likes, 702 bookmarks.
- Original Chinese method and setup prompt in the [Simplified Chinese edition](../zh-CN/prompts/56-multi-device-home-agent-test-fleet.md).
- Limit: hardware topology and runner permissions depend on your home network and OS versions; never expose self-hosted CI runners to untrusted public fork PRs without isolation.
