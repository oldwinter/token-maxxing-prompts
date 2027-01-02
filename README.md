> 🌐 **Language**: **English** | [简体中文 (README.zh-CN.md)](README.zh-CN.md)  
> 📦 Based on [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts), with [additional prompts](#additional-prompts-this-repo) and a Simplified Chinese edition.

# Token Maxxing: the prompt to run before your AI usage resets

**[Browse by task](INDEX.md)** ·
[Planning](INDEX.md#planning-选题与规划) ·
[Code review](INDEX.md#code-review-代码审查与维护) ·
[Refactoring](INDEX.md#refactoring-重构与迁移) ·
[Tests and CI](INDEX.md#tests-and-ci-测试与-ci) ·
[Performance and cost](INDEX.md#performance-and-cost-性能与成本) ·
[Product and design](INDEX.md#product-and-design-产品与设计) ·
[Agent workflows](INDEX.md#agent-workflows-agent-工作流) ·
[Archive](INDEX.md#archive-归档)

You pay a flat monthly fee for Codex, ChatGPT, Claude Code, Claude, Gemini or Cursor.
The tokens don't roll over. When a reset lands, the leftover capacity is gone.

**Need ideas?** Paste the [meta prompt](#the-tokenmaxxing-meta-prompt) into the tool
that holds your context. It suggests what to build with the tokens you are about to lose.

If you use Claude Code or Codex, [sign up on Maven with your email](https://maven.com/cloudyeti/o/38f52c?utm_source=github&utm_content=token-maxxing-prompts) to get a free prompt that scores your repo's setup out of 100 in about 5 minutes, plus a 5-page PDF kit for fixing the weak spots.

## The TokenMaxxing meta prompt

```
I have a lot of AI tokens left before my usage resets, and I want to spend them on
high-leverage work instead of wasting them.

Based on what you know about me — my recent work, projects, notes, files, logs and
goals — give me 10-15 substantial tasks that would genuinely benefit from a lot of
tokens and a large context window.

Think along these lines:
  - mine old or unfinished projects for valuable ideas or assets
  - analyse past work or content and find patterns, opportunities, things worth reviving
  - evaluate whether an existing workflow or "factory" actually produces good results,
    before I optimise it
  - audit my recurring systems, agents, automations and processes; find what is broken,
    duplicated, or produces output nobody uses
  - synthesise scattered notes and logs into reusable knowledge, decisions, or
    source-of-truth documents
  - find recurring mistakes, bottlenecks, and things I keep relearning
  - stress-test an important project or plan
  - turn repeated manual work into a system
  - find contradictions or neglected opportunities across everything I am working on
  - take something partly built and do the heavy work needed to get it near finished

Do not give me generic productivity tasks or random brainstorming. Favour work where
you can read a lot, compare a lot, synthesise deeply, and leave me with something
reusable or actionable.

For each idea, say briefly what you would actually do and what output I would get.

Prioritise ideas that turn things I already have into more leverage.
```

If the short one returns shallow ideas, use the
[longer version](prompts/00-token-maxxing-meta-prompt.md).

## How to run it

1. Run the prompt where your history lives: ChatGPT web, Claude web, or a local agent
   in your project folder. In a fresh chat with no context you get generic output.
2. Hand the ideas to a coding agent on your machine (Codex CLI, Claude Code, Cowork)
   and build them before the reset.

## Turn the settings up

The prompt decides what gets built. These settings decide how much work the agent puts into it.

| To do this | Claude Code | Codex |
|---|---|---|
| Think harder | `/effort xhigh` or `/effort max` | `/model` → **More reasoning…** |
| Split big tasks across agents | `/effort ultracode` | Pick **Ultra** in the same menu |
| Run more subagents | Add "use at least 10 subagents in parallel" to the prompt | Same |
| Use a larger model | `/model opus` | `/model` → `gpt-6.3-astra` |
| Run more jobs per reset | Large model plans, Sonnet subagents do the work | Large model plans, Luna subagents do the work |

[The full guide](guides/turn-it-up.md) shows how to set up, check and turn off each one, and which settings bill you extra.

## The rule

Only spend leftover tokens on work that leaves a **durable artifact**: something
committed, documented, decided, or reusable after the reset.

Prefer outcome maxxing over token maxxing. Spending 500k tokens redesigning five
websites is token maxxing. Spending them on a tested method that keeps improving
fifty websites is outcome maxxing.

## Ready-made prompts

The meta prompt often points at a repo. These are the jobs it usually names. Prompts
1-11, 22-24 and 27-36 cite a published method or the person who ran it, with the limit of
that evidence. 12, 15 and 16 came from an AI assistant's answer and are not yet tested
here; a PR with a real source or your results is welcome. Prompts that were too niche
or overlapped with another one are in [archive/](archive/), so some numbers are skipped.

### Most bookmarked on X

Prompts whose source post has more than 1,000 bookmarks, highest first. Each page links
the post and its author. Counts were read on Dec 23, 2026.

| Bookmarks | # | Prompt | Posted by | What you get back |
|---:|---|--------|-----------|-------------------|
| 40,402 | 28 | [Be delusional](prompts/28-be-delusional.md) | [@poteto](https://x.com/poteto/status/2126754224843473374) | A much bigger change than you would have asked for, with proof |
| 25,673* | 29 | [Never correct it twice](prompts/29-corrections-into-rules.md) | [@trq212](https://x.com/trq212/status/2061907337154367865) | Rules made from the corrections you keep giving |
| 22,612 | 11 | [Find the implicit state machines](prompts/11-implicit-state-machines.md) | [@Voxyz_ai](https://x.com/Voxyz_ai/status/2119444845890617507), after [@steveruizok](https://x.com/steveruizok/status/2116552016218710389) | A map of hidden lifecycles + the bugs they allow |
| 7,895 | 6 | [Mine sessions into a reusable skill](prompts/06-mine-into-skill.md) | [@reach_vb](https://x.com/reach_vb/status/2058538305872949490) | The smallest reusable skill/CLI/subagent |
| 7,610 | 31 | [Pre-launch security check](prompts/31-pre-launch-security-check.md) | [@suraj_sharma14](https://x.com/suraj_sharma14/status/2131313038560989213) | Common holes with a file, a line and a fix |
| 7,561 | 30 | [Delete first](prompts/30-delete-first.md) | [@Voxyz_ai](https://x.com/Voxyz_ai/status/2124548469540974596) | A smaller codebase + a list of doubts to decide |
| 2,900* | 32 | [Find what your agents wait on](prompts/32-agent-wait-audit.md) | [@theo](https://x.com/theo/status/2136193757372686745) | Hours lost to slow commands, polling and sleep + timed fixes |
| 1,805 | 4 | [Code archaeology](prompts/04-code-archaeology.md) | [@emanueledpt](https://x.com/emanueledpt/status/2111457244311347691) | A module map + evidence-backed cleanup candidates |

\* For the whole article or thread. This prompt is one of its examples. The count for 32 is
rounded and was read on Dec 24, 2026.

### All the others

| # | Prompt | What you get back |
|---|--------|-------------------|
| 1 | [Parallel read-only repo audit](prompts/01-parallel-repo-audit.md) | A ranked bug/risk report from specialist reviewers |
| 2 | [Fix one bounded bug category](prompts/02-fix-bug-category.md) | A clean PR with a definition of done + verification |
| 3 | [Test-debt pass](prompts/03-test-debt.md) | Missing tests written, flaky tests isolated |
| 5 | [ADRs from real code](prompts/05-adrs-from-code.md) | Decision records with cited files and commits |
| 7 | [Repo maintenance sweep](prompts/07-repo-maintenance.md) | Triaged issues/PRs + next high-value actions |
| 8 | [Large legacy refactor](prompts/08-large-refactor.md) | A phased plan, then verified steps with a commit each |
| 9 | [Make it faster (benchmark loop)](prompts/09-benchmark-optimization-loop.md) | Measured speed gains + a ledger of every variant |
| 10 | [Mutation-guided test hardening](prompts/10-mutation-test-hardening.md) | Tests proven to catch one class of bug |
| 33 | [Make your CI faster and cheaper](prompts/33-faster-ci.md) | Ranked PRs with step times before and after |
| 34 | [Delete tests that never catch anything](prompts/34-delete-useless-tests.md) | A smaller, faster suite with a reason for each deleted test |
| 35 | [Cut what costs money or makes users wait](prompts/35-cut-costs-and-waits.md) | Small PRs for the ideas that survived a second agent |
| 36 | [Turn your past bugs into CI checks](prompts/36-ci-checks-from-past-bugs.md) | CI checks proven against the commit before each old fix |

For your site and your agents:

| # | Prompt | What you get back |
|---|--------|-------------------|
| 12 | [UI design tournament](prompts/12-ui-design-tournament.md) | 8-12 page versions scored, best ideas merged into one PR |
| 15 | [Evaluation harness for your agents](prompts/15-agent-eval-harness.md) | The cheapest model/setup that passes each task type |
| 16 | [Customer journey testing](prompts/16-customer-journey-testing.md) | Friction points from persona runs + fixes in a PR |

For your plan itself, from people who measured their own usage:

| # | Prompt | What you get back |
|---|--------|-------------------|
| 22 | [Usage autopsy: what ate your limit](prompts/22-usage-autopsy.md) | Your 20 costliest sessions, the cause of each, a rerunnable script |
| 23 | [Price your month at API rates](prompts/23-api-price-receipt.md) | API-equivalent cost by model and project, next to what shipped |
| 24 | [Overnight question queue](prompts/24-overnight-question-queue.md) | 10 research reports by morning, each resumable |

For Claude only:

| # | Prompt | What you get back |
|---|--------|-------------------|
| 27 | [Audit your agent harness](prompts/27-claude-harness-audit.md) | Workarounds built for older Claude models, with a proposed diff |

## Additional Prompts (This Repo)

| # | Prompt | Source | What you get back |
|---|--------|--------|-------------------|
| 37 | [Professional-grade iterative polish](prompts/37-professional-grade-iterative-polish.md) | [@alexalbert__](https://x.com/alexalbert__/status/2135109365401309225) | A visual or interactive piece iterated against references, critiqued by a blind fresh subagent, and delivered with a verified final render |
| 38 | [Preserve agent history for at least 6 months](prompts/38-preserve-agent-history.md) | [@theo](https://x.com/theo/status/2136193754206015597) | All coding agent configs across your machines updated to retain ≥6 months of session history |
| 39 | [Audit compute bottlenecks (COMPUTE WINS)](prompts/39-audit-compute-bottlenecks.md) | [@theo](https://x.com/theo/status/2136193755938222190) | Ranked `COMPUTE WINS` PRs removing CPU/RAM/compute bottlenecks so more agents run in parallel |
| 40 | [10x Win Hunt (10WH)](prompts/40-10x-win-hunt.md) | [@theo](https://x.com/theo/status/2136193758953976207) (inspired by [@tobi](https://x.com/tobi)) | Measured runtime performance PRs (`10WH`) built in dedicated worktrees via a supervised Opus hunting loop |
| 41 | [Turn agent failure history into evals](prompts/41-history-into-evals.md) | [@theo](https://x.com/theo/status/2136193760891724100) | A local Claude Code eval reproducing fleet-wide recurring failures, plus iterated prompts, skills, and tools |
| 42 | [Deep codebase slop audit (SLOP AUDIT)](prompts/42-slop-audit.md) | [@theo](https://x.com/theo/status/2136193762397438207) | A read-only, adversarially vetted, deduplicated report of LLM-generated slop, removable line counts, risks, and real bugs |
| 43 | [Clean up stale PRs and issues](prompts/43-clean-up-prs-and-issues.md) | [@theo](https://x.com/theo/status/2136193765660610755) | A 30-agent full backlog sweep with a 7-day maintainer guard, sample-based human approval, bulk closing, and priority list |
| 44 | [Systematic codebase architecture de-entropy (`/goal`)](prompts/44-architecture-de-entropy-goal.md) | [@Khazix0918](https://x.com/Khazix0918/status/2126324185626734795) | Long-running `/goal` refactoring loop eliminating parallel implementations, enforcing deep modules, deleting superseded code, and locking in CI checks |
| 45 | [100x optimization: three-model exploration, falsification, and execution pipeline](prompts/45-100x-optimization-three-model-pipeline.md) | [@Khazix0918](https://x.com/Khazix0918/status/2130126462825243134) (builds on [#28](prompts/28-be-delusional.md)) | Three-model pipeline (`Gemini /swarm` explore → `Claude` raw-code falsification → `Codex` PRs) plus 5 reusable 100x/90% goal variants |
| 46 | [10 high-leverage agent prompts for deep thinking and codebase audits](prompts/46-ten-high-leverage-agent-prompts.md) | [@Khazix0918](https://x.com/Khazix0918/status/2122268349707219333) | 10 reusable prompts spanning first-principles fixes, steelmanned counter-arguments, Git archaeology, cognitive-load audits, slow-PR scans, and systemic postmortems |
| 47 | [Product UX (8 principles) and Apple-grade motion audit](prompts/47-ux-and-motion-audit.md) | [@Khazix0918](https://x.com/Khazix0918/status/2125110224143171669) | Dual polish prompts: 8 ruthless UX principles and state-transition Apple-grade motion audits backed by Gemini UX advice and GPT pre-merge review |
| 48 | [12-step multi-model distill-and-rewrite workflow](prompts/48-multi-model-distill-and-rewrite.md) | [@Khazix0918](https://x.com/Khazix0918/status/2104833264661987610) ([AIHOT](https://github.com/KKKKhazix/AIHOT)) | Clean-room legacy rewrite playbook: parallel spec distillation, blind rewrite without reading old code, line-by-line parity audits, and 6-hour shadow cutover |
| 49 | [Three-model orchestration `CLAUDE.md` (Claude + Gemini + Codex)](prompts/49-three-model-orchestration-claudemd.md) | [@Khazix0918](https://x.com/Khazix0918/status/2124680457623425334) ([`agent-cast`](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast)) | Reusable `CLAUDE.md` rules for Claude orchestration, Gemini blind planning/UX advice, Codex isolated builds & two-tier pre-CI review, and mechanical guards |
| 50 | [Daily Zone-of-Proximal-Development (ZPD) blind-spot prompt](prompts/50-daily-zpd-blind-spot-prompt.md) | [@Khazix0918](https://x.com/Khazix0918/status/2135563695250092493) | Scheduled daily ZPD cognitive-expansion articles tailored to your memory/history with verifiable citations, deduplication, and 3 concrete check questions |
| 51 | [Read-only production MCP + Web Pro planning to Codex execution](prompts/51-readonly-mcp-pro-planning-to-codex.md) | [@Khazix0918](https://x.com/Khazix0918/status/2100432539563569216) | Quota-arbitrage workflow: minimal-privilege read-only production MCP + GitHub in ChatGPT Pro web for deep planning, then "Add to Codex" to ship verified wins for ~4% weekly quota |
| 52 | [Brownfield bug-history guardrails hill-climb & 3 Big Asks](prompts/52-brownfield-bug-guardrails-hillclimb.md) | [@bcherny](https://x.com/bcherny/status/2136639215517786301) & [@viviancromwell](https://x.com/viviancromwell/status/2136634784550093103) | Overnight hill-climbing CI guardrails (types/lint rules) covering past breakages + 3 outcome-level maintenance Big Asks |
| 53 | [Claude Code creator's 12 end-of-2026 workflows](prompts/53-claude-code-2026-twelve-workflows.md) | [@bcherny](https://x.com/bcherny/status/2135821781680509089) | Cloud Projects, auto mode, nested `.claude/skills/verify`, weekly routines, `PRODUCT/DESIGN/SECURITY.md`, hard numerical targets, and outcome-first prompts |
| 54 | [Anti-slop taste & design decision log](prompts/54-anti-slop-taste-decision-log.md) | [@trq212](https://x.com/trq212/status/2136923689232855137) | A running list of every unspecified taste/design decision made during implementation plus the alternatives considered |
| 55 | [6-step agent rules & skills pruning audit with codeword negative control](prompts/55-prune-agent-rules-and-skills-codeword-verify.md) | [@HiTw93](https://x.com/hitw93/status/2136827637171732903) | Approval-first 20–30% context/skills trim, layered routing verified by a fresh agent + codeword negative control, and a permanent size ratchet |
| 56 | [Multi-device home AI agent test fleet & lockfile unattended CI/QA](prompts/56-multi-device-home-agent-test-fleet.md) | [@HiTw93](https://x.com/HiTw93/status/2122266871827398881) | Dedicated macOS/iOS/Windows/Linux agent lab, text-first `ax tree` + `CGEvent` GUI CLI, self-hosted CI pre-checks, and atomic `noclobber` screen lockfiles |
| 57 | [`autoresearch`: single-metric overnight autonomous Git experiment loop](prompts/57-autoresearch-single-metric-overnight-loop.md) | [@karpathy](https://x.com/karpathy/status/2030371219518931079) & [@tobi](https://x.com/tobi/status/2030771823151853938) | Two-file (`program.md` + target) overnight Git loop running fixed-budget experiments, keeping strict scalar wins, reverting regressions, and logging `results.tsv` |
| 58 | [Declarative success criteria & naive-first optimization loop](prompts/58-declarative-success-criteria-naive-first-loop.md) | [@karpathy](https://x.com/karpathy/status/2015883857489522876) | Declarative goal + naive-first correctness oracle + browser/test loop paired with explicit anti-sycophancy and anti-bloat guardrails |
| 59 | [Overnight persona-driven `/dogfood` loop](prompts/59-overnight-persona-dogfood-loop.md) | [@kieranklaassen](https://x.com/kieranklaassen/status/2059378058822635918) | Overnight Compound Engineering (`Plan → Work → Review → Compound`) `/dogfood` loop using real personas and strategy docs to find, fix, and compound product improvements |
| 60 | [Loop-driven debt cleanup & checkpoint-resumable `checklist.md` refactors](prompts/60-loop-driven-checklist-debt-cleanup.md) | [@steipete](https://x.com/steipete/status/2063697162748260627) & [@0xSero](https://x.com/0xSero/status/2045762761842397368) | Disk-backed `checklist.md` / `docs/refactor/` debt tracker driven by recurring `/loop` ticks that self-heal from the latest checkpoint |
| 61 | [Dual-model cross-fill planning, Tech-Lead subagent delegation & cross-session handoff](prompts/61-dual-model-tech-lead-subagent-handoff.md) | [@dotey](https://x.com/dotey/status/2132331712168210781) | Dual-model (Fable 5.2 + GPT-6.3 Astra) plan cross-fill, Tech-Lead main session delegating to `opus` subagents (`/autocompact 300k`), and cross-session Handoff prompts |
| 62 | [Overnight continuous-mode full companion app build](prompts/62-overnight-continuous-mode-app-build.md) | [@vista8](https://x.com/vista8/status/2136981197972742645) | Launch spec & pre-sleep checklist for running GPT-6.3 Astra / Codex continuous mode 8–12h unattended to ship a complete native companion app |
| 63 | [End-to-end 7-step multimodal 3D modeling, rigging, physics, VFX & audio pipeline](prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md) | [@op7418](https://x.com/op7418/status/2136314128528740462) | 7-stage Blender + GPT-Image + Codex audio production prompt covering 360° modeling, dual UVs, skeletal rigging, motion, physics, volumetric dust VFX, and foley audio |
| 64 | [Poteto ambitious targets quartet: 100x rewrite, halve the codebase, bug-to-fuzz & hidden invariants](prompts/64-poteto-ambitious-targets-quartet.md) | [@poteto](https://github.com/cursor/plugins/tree/main/pstack) via [@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631) (paired with [#28](prompts/28-be-delusional.md)) | Prompts `#1–#4`: 100x rewrite, delete half the code, bug-to-property/fuzz stress tests, and formal hidden-invariant proofs with `pstack` links |
| 65 | [Poteto pre-execution alignment & meta-prompting](prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md) | [@poteto](https://github.com/cursor/plugins/tree/main/pstack) via [@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631) | Prompts `#5–#9`: `/in-your-own-words`, `/reframe` domain vocabulary, `/sharpen` 4-question expert upgrade, `/bro` plain speech, and `/ketchup` executive briefing |
| 66 | [Poteto 4-step non-coding daily automation sequence & social case adoption](prompts/66-poteto-non-coding-four-step-automation.md) | [@poteto](https://github.com/cursor/plugins/tree/main/pstack) via [@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631) | Prompts `#10–#13` + Bonus A: 4-step goal-first daily workflow handoff (reverse interview → lock-execution dump → one-question-at-a-time tacit extraction → script upgrade) + social case adoption |
| 67 | [Poteto code-as-plan: multi-prototype selection, dual-architecture & bug-preserving migration](prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md) | [@poteto](https://github.com/cursor/plugins/tree/main/pstack) via [@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631) | Prompts `#14–#16` + Bonus B: `/arena` competing prototypes, `/architect` dual skeletons with 3 iron laws, bug-preserving verifiable migrations, and `/why` + `/how` Git archaeology |
| 68 | [Poteto 5-tier proof ladder: proof-driven bugfix, evidence-only review & attack the premise](prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md) | [@poteto](https://github.com/cursor/plugins/tree/main/pstack) via [@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631) | 5-tier evidence ladder + Prompts `#17–#19`: 3-piece bugfix proof package, `/interrogate` & `/blast-radius` runtime-proof-only review, and stop-and-attack-the-premise after two failures |
| 69 | [Poteto inverted guardrail pyramid: repeat-mistake encoding, comment weeding & anti-slop](prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md) | [@poteto](https://github.com/cursor/plugins/tree/main/pstack) via [@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631) | Inverted effort pyramid + Prompts `#20–#22`: `/correct` repeat-mistake hard checks proven on past bugs, `/no-comments` workaround weeding, and `/unslop` anti-slop + anti-sycophancy clause |

## Rules for big and unattended runs

- **Write the plan first.** Most plans have a rolling ~5-hour cap and a weekly cap. A
  cap can stop a job mid-run. A `PLAN.md` lets you resume instead of restart.
- **Use a worktree or a branch.** Unattended changes never land in your working tree.
- **Allowlist tools.** A job scoped to read, edit and test cannot delete things.
- **Open PRs, don't merge.** The review is the point.
- **Run the tests between phases** and stop on failure.
- **Use smaller subagents.** Run the grunt work (search, per-file edits, first-pass
  review) on a smaller model with fast mode off. Keep the large model for the plan,
  the verification of findings, and the final report.
- **Give each subagent its own piece of work.** Past about 6 on the same question, they
  mostly duplicate each other.

Further reading on overnight runs:
[playbook](https://trystandby.com/guides/run-claude-code-overnight) ·
[what breaks](https://medium.com/@evekhm/running-claude-code-autonomously-overnight-what-breaks-and-how-to-fix-it-3bee3bd958b5) ·
[60 PRs in one night](https://www.developersdigest.tech/blog/12-tools-in-one-night-with-claude-code) ·
[spec-queue runner](https://github.com/igdutra/claude-overnight)

## Archived Prompts (`archive/`)

The following 9 prompts were archived upstream because they are niche or overlap with other entries; all 9 are preserved here with Simplified Chinese companions:

| # | Prompt | What you get back |
|---|--------|-------------------|
| 13 | [Revenue leak investigation](archive/13-revenue-leak-investigation.md) | Where existing traffic fails to turn into revenue, plus a fix for the worst leak |
| 14 | [Best-in-class product challenge](archive/14-best-in-class-challenge.md) | A clear category-leading win on one specific product dimension |
| 17 | [Go-to-market research](archive/17-gtm-research.md) | Target buyers, distribution channels, and an engineering-grade prospect list |
| 18 | [Video back-catalog optimization](archive/18-video-back-catalog.md) | Evergreen old videos worth reviving and evidence-backed optimization experiments |
| 19 | [Portfolio investment committee](archive/19-portfolio-investment-committee.md) | An investment-committee verdict across every project you run |
| 20 | [Improve the machine that improves your projects](archive/20-improve-the-machine.md) | Cross-project workflow upgrades that compound across every later run |
| 21 | [Turn old agent sessions into evals](archive/21-agent-trace-evals.md) | A private eval suite from local agent history that checks whether setup changes prevent past mistakes |
| 25 | [Reset-day oracle](archive/25-reset-day-oracle.md) | Hardest non-urgent questions queued for max-effort runs right after weekly quota resets |
| 26 | [Run a job only when quota is spare](archive/26-quota-gated-background-runs.md) | A quota-gated background runner that spends only capacity that would otherwise expire |

## Contribute

Ran it and got a job worth stealing? Open a PR with a new file under `prompts/`, or an
issue with the prompt, the tool, and a before-and-after table of what you measured. The job must leave a durable artifact.

When adding a prompt or syncing upstream, check for number conflicts in both `prompts/`
and `archive/`. Preserve published numbers and paths. Mirror the English path under
`zh-CN/`, update both READMEs and link both editions in one row of the [task index](INDEX.md).
Run `python3 scripts/check_repo.py` before opening a PR to verify bilingual parity, links, banners, and index completeness.

## Sources

- r/codex — [ideas on what to do with resets](https://www.reddit.com/r/codex/comments/1up0622/)
- r/codex — [how do you use resets](https://www.reddit.com/r/codex/comments/1uh20ru/)

Video walkthrough coming on [CloudYeti](https://www.youtube.com/@CloudYeti).
Write-up: [cloudyeti.io/blog](https://cloudyeti.io/blog).

## License

MIT — see [LICENSE](LICENSE).
