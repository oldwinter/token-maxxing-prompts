> 🌐 [简体中文原版](../zh-CN/prompts/44-architecture-de-entropy-goal.md) · [Back to README](../README.md)

# 44. Systematic codebase architecture de-entropy (`/goal`)

> Source: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2126324185626734795) (Nov 27, 2026 · 557K views · 5,725 likes · 11,915 bookmarks; originally published in Simplified Chinese).

Run a long-horizon, self-converging refactoring goal (`/goal`) that strips accumulated architectural entropy out of a codebase—consolidating parallel implementations, enforcing deep module boundaries, deleting superseded code, and locking in machine-enforceable checks so many agents can develop in parallel without tripping over legacy drift.

**Copy-paste (English translation of the Chinese original):**

```
/goal Systematically reduce architectural entropy across the entire codebase through normalization, module decoupling, and complexity governance, progressively evolving it into a highly structured, easy-to-understand, easy-to-maintain engineering system well suited for parallel development by many agents.

Core Mindset:

Assume today is Day 1 of this product, except we already know all real requirements, business constraints, and product behavior. Think about what this codebase would ideally look like from scratch, then converge toward that ideal state through safe, incremental, verifiable refactors.

Optimize for the following engineering properties:

1. Single Source of Truth
   Every business rule, data definition, configuration, state, and design specification must have one unambiguous authoritative source.

2. Canonical Implementation
   Keep only one standard implementation for the same semantics and responsibility. Thoroughly eliminate legacy parallel implementations, duplicated logic, temporary patches, meaningless compatibility layers, and coexisting technical approaches. Keep compatibility behavior only when backed by real callers or explicit contracts.

3. Deep Modules
   Follow John Ousterhout's A Philosophy of Software Design. Encapsulate complexity inside modules and expose capabilities through the simplest, most stable interfaces possible. Eliminate shallow modules, pass-through forwarding layers, and abstractions that leak internal implementation details.

4. High Cohesion, Low Coupling
   Every module must have clear responsibility, ownership, and dependency direction. Keep modules highly cohesive internally and communicate across modules through stable contracts. Eliminate circular dependencies, implicit coupling, cross-layer access, and shared mutable state.

5. Locality of Change
   Changing one business concept should require editing as close to one logical location as possible. Eliminate situations where a single change forces synchronized edits across many unrelated files.

6. Deletion over Accumulation
   Always ask first whether unnecessary complexity can be deleted. Whenever a new canonical implementation is introduced, audit and migrate all legacy callers, then delete the superseded implementation once verified safe. Never allow old and new systems to coexist indefinitely.

7. Enforceable Architecture
   Turn established engineering conventions into machine-enforceable constraints using the type system, linters, AST checks, contract tests, and CI so future development cannot reintroduce eliminated chaos.

Execution Workflow:

First, understand the entire codebase's real business domain, architecture, historical decisions, module relationships, tech stack, existing tests, and production constraints.

Build a complete architecture map, dependency graph, state-ownership map, inventory of duplicate implementations, inventory of technical approaches, and list of convention violations.

Audit and govern each area systematically:

- UI components and design system
- Business logic and domain models
- API interfaces and data contracts
- State management and data flow
- Data access and caching
- Configuration and environment variables
- Error handling and retry mechanisms
- Logging and observability
- Permissions and authentication
- Naming, directory structure, and module boundaries
- Utility functions and shared infrastructure
- Testing, build, and developer tooling

Continuously run the following loop:

Scan the entire system
→ Detect architectural entropy and convention drift
→ Analyze real callers and dependency relationships
→ Propose multiple refactoring options
→ Select the option with the lowest total complexity
→ Establish behavior baselines and tests
→ Complete one full batch of migrations
→ Delete the superseded legacy implementation
→ Run an independent review
→ Execute verification
→ Add anti-regression constraints
→ Record results and proceed to the next round

Every refactoring round must close the full loop. Never introduce a new abstraction, directory, or interface without migrating its original callers.

Apply the Deletion Test to every layer of abstraction: if this layer is deleted, does complexity disappear, or does it spill out to callers? Only abstractions that genuinely encapsulate complexity deserve to stay.

Acceptance Criteria:

- Every core business concept has one clear authoritative implementation.
- Every core module has clear responsibilities and public interfaces.
- No unexplained duplicate implementations exist for the same semantics.
- No unapproved circular dependencies exist among core modules.
- Business logic is cleanly decoupled from UI, storage, frameworks, and external services.
- New features can be implemented within clear module boundaries.
- Key architectural conventions are backed by automated anti-regression checks.
- All existing functionality, data compatibility, and external contracts remain intact.

Prohibited: over-abstraction, pointless directory shuffling, sacrificing readability just to shrink line count, and merging semantically distinct concepts solely for superficial uniformity.

Execute inside an isolated Git worktree, with each valid batch of improvements in its own commit. Continuously maintain a progress log, architecture decision records (ADRs), and a prioritized optimization backlog.

When encountering items that require product decisions, major architectural shifts, or breaking migrations, record them as pending confirmation and continue with other independent tasks.

Do not ask after each round whether to continue. Keep executing autonomously until all high-value governance tasks converge, the run budget is reached, or no further safely executable improvements remain.
```

**Notes**

- Pairs closely with Khazix's companion [`leader`](https://github.com/KKKKhazix/khazix-skills) skill, which uses a Goal + Harness pattern (7 scoping questions) to frame long-running `/goal` specs before letting agents run overnight.
- The **Deletion Test** and **closed-loop migration rule** (never leave old and new implementations side-by-side) prevent the most common failure mode of autonomous refactors: adding a shiny "clean" wrapper on top of legacy code instead of actually removing entropy.
- Related prompts in this repo: [Prompt 8 (Large legacy refactor)](08-large-refactor.md), [Prompt 30 (Delete first)](30-delete-first.md), and [Prompt 42 (Deep codebase slop audit)](42-slop-audit.md).

**Origin**

- [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2126324185626734795), Nov 27, 2026 — 557K views, 5,725 likes, 11,915 bookmarks.
- Original Chinese prompt preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/44-architecture-de-entropy-goal.md). Companion skills repo: [`KKKKhazix/khazix-skills`](https://github.com/KKKKhazix/khazix-skills).
- Limit: not yet run and measured by this repo. Open a PR with your result.
