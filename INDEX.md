# Prompts by task · 按任务找 Prompt

[English home](README.md) · [中文主页](README.zh-CN.md) · [Settings guide](guides/turn-it-up.md) · [设置指南](zh-CN/guides/turn-it-up.md)

Each number identifies a file, which may contain several prompts. To switch languages, open the other link in the same row.

每个编号对应一个文件，里面可能有多条 Prompt。要切换语言，打开同一行的另一个链接即可。

[Planning 选题与规划](#planning-选题与规划) ·
[Code review 代码审查与维护](#code-review-代码审查与维护) ·
[Refactoring 重构与迁移](#refactoring-重构与迁移) ·
[Tests and CI 测试与 CI](#tests-and-ci-测试与-ci) ·
[Performance and cost 性能与成本](#performance-and-cost-性能与成本) ·
[Product and design 产品与设计](#product-and-design-产品与设计) ·
[Agent workflows Agent 工作流](#agent-workflows-agent-工作流) ·
[Archive 归档](#archive-归档)

## Planning (选题与规划)

| # | English | 简体中文 |
|---|---------|----------|
| 00 | [Find work worth doing before a reset](prompts/00-token-maxxing-meta-prompt.md) | [在额度重置前挑选值得做的任务](zh-CN/prompts/00-token-maxxing-meta-prompt.md) |
| 24 | [Queue research questions overnight](prompts/24-overnight-question-queue.md) | [把待研究的问题排成过夜队列](zh-CN/prompts/24-overnight-question-queue.md) |
| 28 | [Set a 100× target and demand proof](prompts/28-be-delusional.md) | [设定 100 倍目标并要求实证](zh-CN/prompts/28-be-delusional.md) |
| 50 | [Explore a blind spot each day](prompts/50-daily-zpd-blind-spot-prompt.md) | [每天探索一个认知盲区](zh-CN/prompts/50-daily-zpd-blind-spot-prompt.md) |
| 58 | [Define success and build a simple baseline](prompts/58-declarative-success-criteria-naive-first-loop.md) | [明确验收标准，先做出正确的基础版](zh-CN/prompts/58-declarative-success-criteria-naive-first-loop.md) |
| 64 | [Set ambitious goals for rewrites, tests and proofs](prompts/64-poteto-ambitious-targets-quartet.md) | [为重写、测试和证明设定高难度目标](zh-CN/prompts/64-poteto-ambitious-targets-quartet.md) |
| 65 | [Clarify the task before starting](prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md) | [动手前对齐需求与术语](zh-CN/prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md) |

## Code review (代码审查与维护)

| # | English | 简体中文 |
|---|---------|----------|
| 01 | [Audit a repository in parallel, read only](prompts/01-parallel-repo-audit.md) | [并行只读审查代码库](zh-CN/prompts/01-parallel-repo-audit.md) |
| 02 | [Fix one class of bugs](prompts/02-fix-bug-category.md) | [集中修复一类 Bug](zh-CN/prompts/02-fix-bug-category.md) |
| 04 | [Trace code history and find cleanup candidates](prompts/04-code-archaeology.md) | [追溯代码历史，找出可清理的模块](zh-CN/prompts/04-code-archaeology.md) |
| 05 | [Write decision records from code and commits](prompts/05-adrs-from-code.md) | [从代码和提交记录还原架构决策](zh-CN/prompts/05-adrs-from-code.md) |
| 07 | [Triage issues and pull requests](prompts/07-repo-maintenance.md) | [给 Issue 和 PR 排优先级](zh-CN/prompts/07-repo-maintenance.md) |
| 11 | [Map hidden state machines](prompts/11-implicit-state-machines.md) | [梳理隐式 State Machine](zh-CN/prompts/11-implicit-state-machines.md) |
| 31 | [Check security before launch](prompts/31-pre-launch-security-check.md) | [上线前检查安全性](zh-CN/prompts/31-pre-launch-security-check.md) |
| 42 | [Identify low-quality AI-generated code](prompts/42-slop-audit.md) | [排查 AI 生成的冗余与 Slop 代码](zh-CN/prompts/42-slop-audit.md) |
| 43 | [Clean up stale PRs and issues](prompts/43-clean-up-prs-and-issues.md) | [清理长期搁置的 PR 和 Issue](zh-CN/prompts/43-clean-up-prs-and-issues.md) |
| 46 | [Question assumptions and audit code with ten prompts](prompts/46-ten-high-leverage-agent-prompts.md) | [用十条 Prompt 检验假设、审查代码](zh-CN/prompts/46-ten-high-leverage-agent-prompts.md) |
| 68 | [Verify bug fixes and reviews with runtime evidence](prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md) | [用运行证据验证修复和评审结论](zh-CN/prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md) |
| 70 | [Audit and fix bugs in rounds until clean](prompts/70-audit-in-rounds.md) | [分区域多轮审计并修复 Bug 直至收口](zh-CN/prompts/70-audit-in-rounds.md) |

## Refactoring (重构与迁移)

| # | English | 简体中文 |
|---|---------|----------|
| 08 | [Refactor legacy code in stages](prompts/08-large-refactor.md) | [分阶段重构遗留代码](zh-CN/prompts/08-large-refactor.md) |
| 30 | [Identify code to delete](prompts/30-delete-first.md) | [找出可以删除的代码](zh-CN/prompts/30-delete-first.md) |
| 44 | [Consolidate competing implementations](prompts/44-architecture-de-entropy-goal.md) | [合并重复实现，梳理模块边界](zh-CN/prompts/44-architecture-de-entropy-goal.md) |
| 48 | [Extract a spec and verify a rewrite](prompts/48-multi-model-distill-and-rewrite.md) | [提炼规格，验证重写前后行为一致](zh-CN/prompts/48-multi-model-distill-and-rewrite.md) |
| 60 | [Resume a refactor from a checklist](prompts/60-loop-driven-checklist-debt-cleanup.md) | [用清单记录重构进度，随时接着做](zh-CN/prompts/60-loop-driven-checklist-debt-cleanup.md) |
| 67 | [Compare prototypes and plan a migration](prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md) | [比较原型与架构，规划保真迁移](zh-CN/prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md) |
| 73 | [Roll out one upgrade across multiple repos in parallel](prompts/73-multi-repo-upgrade-wave.md) | [用 Swarm 并行跨多个 Repo 推进同一项升级](zh-CN/prompts/73-multi-repo-upgrade-wave.md) |

## Tests and CI (测试与 CI)

| # | English | 简体中文 |
|---|---------|----------|
| 03 | [Fill test gaps and isolate flaky tests](prompts/03-test-debt.md) | [补齐缺失测试，隔离不稳定用例](zh-CN/prompts/03-test-debt.md) |
| 10 | [Use mutations to check test quality](prompts/10-mutation-test-hardening.md) | [用 Mutation Testing 检验用例质量](zh-CN/prompts/10-mutation-test-hardening.md) |
| 15 | [Compare agent setups with an evaluation harness](prompts/15-agent-eval-harness.md) | [搭建评测框架，比较 Agent 配置](zh-CN/prompts/15-agent-eval-harness.md) |
| 33 | [Reduce CI time and cost](prompts/33-faster-ci.md) | [降低 CI 耗时和费用](zh-CN/prompts/33-faster-ci.md) |
| 34 | [Remove tests that catch nothing](prompts/34-delete-useless-tests.md) | [删除无法发现问题的测试](zh-CN/prompts/34-delete-useless-tests.md) |
| 36 | [Replay past bugs to verify CI checks](prompts/36-ci-checks-from-past-bugs.md) | [回放历史 Bug，验证 CI 检查](zh-CN/prompts/36-ci-checks-from-past-bugs.md) |
| 41 | [Turn recurring agent failures into evals](prompts/41-history-into-evals.md) | [把 Agent 的反复失误转成评测用例](zh-CN/prompts/41-history-into-evals.md) |
| 52 | [Prevent regressions with types and lint rules](prompts/52-brownfield-bug-guardrails-hillclimb.md) | [用类型和静态检查防止回归](zh-CN/prompts/52-brownfield-bug-guardrails-hillclimb.md) |
| 56 | [Run automated tests across devices](prompts/56-multi-device-home-agent-test-fleet.md) | [搭建跨设备自动化测试环境](zh-CN/prompts/56-multi-device-home-agent-test-fleet.md) |
| 71 | [Test whether installed skills improve bug fixes](prompts/71-test-your-skills.md) | [回放历史 Bug 评测已装 Skills 是否有效](zh-CN/prompts/71-test-your-skills.md) |
| 72 | [Inject tool faults to catch false success claims](prompts/72-break-your-agents-tools.md) | [注入工具故障，排查 Agent 虚报成功](zh-CN/prompts/72-break-your-agents-tools.md) |
| 74 | [Build a feature in TDD waves with a blind verifier](prompts/74-tdd-wave-swarm.md) | [用 TDD 分波次 Swarm 开发并由盲评 Verifier 验收](zh-CN/prompts/74-tdd-wave-swarm.md) |

## Performance and cost (性能与成本)

| # | English | 简体中文 |
|---|---------|----------|
| 09 | [Measure speedups with a benchmark loop](prompts/09-benchmark-optimization-loop.md) | [用 Benchmark 循环反复验证提速效果](zh-CN/prompts/09-benchmark-optimization-loop.md) |
| 22 | [Find the sessions that used up your quota](prompts/22-usage-autopsy.md) | [找出消耗额度最多的会话](zh-CN/prompts/22-usage-autopsy.md) |
| 23 | [Price a month of usage at API rates](prompts/23-api-price-receipt.md) | [按 API 费率估算每月用量成本](zh-CN/prompts/23-api-price-receipt.md) |
| 32 | [Measure where agents spend time waiting](prompts/32-agent-wait-audit.md) | [找出 Agent 花时间等待的环节](zh-CN/prompts/32-agent-wait-audit.md) |
| 35 | [Cut app costs and user wait times](prompts/35-cut-costs-and-waits.md) | [降低应用开销，缩短用户等待时间](zh-CN/prompts/35-cut-costs-and-waits.md) |
| 39 | [Find CPU and memory bottlenecks](prompts/39-audit-compute-bottlenecks.md) | [排查 CPU 和内存瓶颈](zh-CN/prompts/39-audit-compute-bottlenecks.md) |
| 40 | [Look for a tenfold runtime improvement](prompts/40-10x-win-hunt.md) | [寻找运行速度提升十倍的机会](zh-CN/prompts/40-10x-win-hunt.md) |
| 45 | [Test a 100× optimization with three models](prompts/45-100x-optimization-three-model-pipeline.md) | [用三个模型验证 100 倍优化方案](zh-CN/prompts/45-100x-optimization-three-model-pipeline.md) |
| 57 | [Run overnight experiments on one metric](prompts/57-autoresearch-single-metric-overnight-loop.md) | [用一夜时间反复优化单个指标](zh-CN/prompts/57-autoresearch-single-metric-overnight-loop.md) |

## Product and design (产品与设计)

| # | English | 简体中文 |
|---|---------|----------|
| 12 | [Compare UI variants in a design tournament](prompts/12-ui-design-tournament.md) | [让多版界面同场比选](zh-CN/prompts/12-ui-design-tournament.md) |
| 16 | [Test the customer journey](prompts/16-customer-journey-testing.md) | [测试完整客户旅程](zh-CN/prompts/16-customer-journey-testing.md) |
| 37 | [Polish a visual or interactive piece against references](prompts/37-professional-grade-iterative-polish.md) | [对照参考作品迭代打磨视觉与交互](zh-CN/prompts/37-professional-grade-iterative-polish.md) |
| 47 | [Review UX and motion together](prompts/47-ux-and-motion-audit.md) | [审查用户体验和动效](zh-CN/prompts/47-ux-and-motion-audit.md) |
| 54 | [Log design choices and alternatives](prompts/54-anti-slop-taste-decision-log.md) | [记录设计决策和备选方案](zh-CN/prompts/54-anti-slop-taste-decision-log.md) |
| 59 | [Test as different users overnight](prompts/59-overnight-persona-dogfood-loop.md) | [模拟不同用户，连夜试用并改进产品](zh-CN/prompts/59-overnight-persona-dogfood-loop.md) |
| 62 | [Build a companion app overnight](prompts/62-overnight-continuous-mode-app-build.md) | [通宵构建配套应用](zh-CN/prompts/62-overnight-continuous-mode-app-build.md) |
| 63 | [Model, rig and animate a 3D scene with sound](prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md) | [制作含绑定、动画与音效的 3D 场景](zh-CN/prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md) |
| 75 | [Build an end-to-end flow with a live browser verifier](prompts/75-fullstack-build-with-browser-verifier.md) | [并行构建端到端功能并配实时浏览器 Verifier 验收](zh-CN/prompts/75-fullstack-build-with-browser-verifier.md) |

## Agent workflows (Agent 工作流)

| # | English | 简体中文 |
|---|---------|----------|
| 06 | [Turn past sessions into a reusable skill](prompts/06-mine-into-skill.md) | [从历史会话提炼可复用的 Skill](zh-CN/prompts/06-mine-into-skill.md) |
| 27 | [Find obsolete workarounds in Claude API calls](prompts/27-claude-harness-audit.md) | [排查 Claude API 调用中过时的变通逻辑](zh-CN/prompts/27-claude-harness-audit.md) |
| 29 | [Turn repeated corrections into rules](prompts/29-corrections-into-rules.md) | [把反复纠正的问题写成规则](zh-CN/prompts/29-corrections-into-rules.md) |
| 38 | [Keep at least six months of agent history](prompts/38-preserve-agent-history.md) | [保留至少六个月的 Agent 会话记录](zh-CN/prompts/38-preserve-agent-history.md) |
| 49 | [Coordinate Claude, Gemini and Codex](prompts/49-three-model-orchestration-claudemd.md) | [编排 Claude、Gemini 与 Codex 协作](zh-CN/prompts/49-three-model-orchestration-claudemd.md) |
| 51 | [Plan with read-only MCP and hand off to Codex](prompts/51-readonly-mcp-pro-planning-to-codex.md) | [用只读 MCP 制定计划，再交给 Codex](zh-CN/prompts/51-readonly-mcp-pro-planning-to-codex.md) |
| 53 | [Explore twelve Claude Code workflows](prompts/53-claude-code-2026-twelve-workflows.md) | [了解十二种 Claude Code 工作流](zh-CN/prompts/53-claude-code-2026-twelve-workflows.md) |
| 55 | [Trim rules and skills, then verify what still loads](prompts/55-prune-agent-rules-and-skills-codeword-verify.md) | [精简规则与 Skill，验证加载效果](zh-CN/prompts/55-prune-agent-rules-and-skills-codeword-verify.md) |
| 61 | [Delegate work and hand off across sessions](prompts/61-dual-model-tech-lead-subagent-handoff.md) | [分派子任务，跨会话交接进度](zh-CN/prompts/61-dual-model-tech-lead-subagent-handoff.md) |
| 66 | [Automate everyday tasks outside coding](prompts/66-poteto-non-coding-four-step-automation.md) | [把日常非编程任务交给 Agent](zh-CN/prompts/66-poteto-non-coding-four-step-automation.md) |
| 69 | [Prevent repeat mistakes and prune noisy comments](prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md) | [防止重复犯错，清理冗余注释](zh-CN/prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md) |

## Archive (归档)

| # | English | 简体中文 |
|---|---------|----------|
| 13 | [Investigate revenue leaks](archive/13-revenue-leak-investigation.md) | [排查营收漏斗](zh-CN/archive/13-revenue-leak-investigation.md) |
| 14 | [Make one product feature best in class](archive/14-best-in-class-challenge.md) | [让产品在一个维度上做到同类最佳](zh-CN/archive/14-best-in-class-challenge.md) |
| 17 | [Research a go-to-market strategy](archive/17-gtm-research.md) | [调研市场进入策略](zh-CN/archive/17-gtm-research.md) |
| 18 | [Revisit a video back catalog](archive/18-video-back-catalog.md) | [优化历史视频库](zh-CN/archive/18-video-back-catalog.md) |
| 19 | [Review a portfolio of projects](archive/19-portfolio-investment-committee.md) | [评估项目组合](zh-CN/archive/19-portfolio-investment-committee.md) |
| 20 | [Improve the workflow behind your projects](archive/20-improve-the-machine.md) | [改进跨项目的工作流程](zh-CN/archive/20-improve-the-machine.md) |
| 21 | [Turn past agent sessions into evals](archive/21-agent-trace-evals.md) | [将历史 Agent 会话转成评测用例](zh-CN/archive/21-agent-trace-evals.md) |
| 25 | [Save hard questions for reset day](archive/25-reset-day-oracle.md) | [把难题留到额度重置日](zh-CN/archive/25-reset-day-oracle.md) |
| 26 | [Run background jobs only with spare quota](archive/26-quota-gated-background-runs.md) | [只在额度富余时运行后台任务](zh-CN/archive/26-quota-gated-background-runs.md) |
