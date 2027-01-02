> 🌐 **语言 / Language**: [English (README.md)](README.md) | **简体中文**  
> 📦 基于上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)，包含[本仓额外收录的 Prompts](#本仓额外收录-prompts)，并配套提供简体中文版（专有名词与工程术语沿用英文）。

# Token Maxxing：在 AI 使用额度重置前运行的 Prompts

**[双语任务索引](INDEX.md)** ·
[选题与规划](INDEX.md#planning-选题与规划) ·
[代码审查与维护](INDEX.md#code-review-代码审查与维护) ·
[重构与迁移](INDEX.md#refactoring-重构与迁移) ·
[测试与 CI](INDEX.md#tests-and-ci-测试与-ci) ·
[性能与成本](INDEX.md#performance-and-cost-性能与成本) ·
[产品与设计](INDEX.md#product-and-design-产品与设计) ·
[Agent 工作流](INDEX.md#agent-workflows-agent-工作流) ·
[归档](INDEX.md#archive-归档)

你按月为 Codex、ChatGPT、Claude Code、Claude、Gemini 或 Cursor 支付固定订阅费。
未用完的 tokens 不会结转到下个周期。一旦额度重置，剩余容量就会直接清零。

**可以从下方的 [Meta Prompt](#tokenmaxxing-meta-prompt) 开始，或直接挑选一条[开箱即用的 Prompt](#开箱即用的-prompts)。** 把它粘贴到 Claude Code、Codex 或 Antigravity（含 `/swarm`）中，让额度重置前剩下的 tokens 沉淀为持久产出。

如果你使用 Claude Code 或 Codex，可以[在 Maven 上填写邮箱注册](https://maven.com/cloudyeti/o/38f52c?utm_source=github&utm_content=token-maxxing-prompts)，免费获取一条约 5 分钟即可为你的 repo 配置打分（满分 100）的 prompt，以及一份 5 页的薄弱环节修复 PDF 指南。

## TokenMaxxing Meta Prompt

```
我在使用额度重置前还剩大量 AI tokens，希望把它们花在高杠杆工作上，而不是白白浪费。

基于你对我的了解——我近期的工作、项目、笔记、文件、日志和目标——给我列出 10-15 项真正能从大量 tokens 和大 context window 中受益的实质性任务。

请重点沿着这些方向思考：
  - 挖掘老旧或未完成的项目，找出有价值的想法或资产
  - 分析过往工作或内容，发现规律、机会以及值得重启的事项
  - 在优化之前，先评估现有工作流或“生产流水线”是否真的产出了好结果
  - 审计我定期运行的系统、agents、自动化流程和机制；找出损坏、重复或产出无人使用的环节
  - 将零散的笔记和日志整合为可复用的知识、决策记录或单一事实来源（source-of-truth）文档
  - 找出反复出现的错误、瓶颈，以及我一直在重复踩坑重学的东西
  - 对重要项目或计划进行压力测试
  - 把重复性的手动工作改造成自动化系统
  - 找出我当前所有工作中的矛盾点或被忽视的机会
  - 接手某个半成品，完成将其推进到接近交付所需的重活

不要给我泛泛的效率建议或漫无目的的头脑风暴。优先选择那些需要你大量阅读、大规模对比、深度综合分析，并能给我留下可复用或可执行成果的工作。

针对每个想法，简要说明你会实际执行什么操作，以及我会拿到什么产出物。

优先排序那些能把我已有资产转化为更高杠杆的想法。
```

如果简短版返回的想法过于肤浅，请使用[完整版](zh-CN/prompts/00-token-maxxing-meta-prompt.md)（[EN](prompts/00-token-maxxing-meta-prompt.md)）。

## 如何运行

1. 在保存你历史记录的工具中运行这条 prompt：ChatGPT 网页版、Claude 网页版，或位于你项目目录中的本地 agent。在没有任何上下文的新对话里运行，只会得到泛泛的结果。
2. 把筛出来的想法交给本机上的编程 agent（Codex CLI、Claude Code、Cowork），在额度重置前把它们做出来。

## 调高设置

Prompt 决定做什么，下面这些设置决定 agent 在上面投入多少算力与深度。

| 目标 | Claude Code | Codex |
|---|---|---|
| 更深度思考 | `/effort xhigh` 或 `/effort max` | `/model` → **More reasoning…** |
| 将大任务拆给多个 agents | `/effort ultracode` | 在同一菜单中选择 **Ultra** |
| 运行更多 subagents | 在 prompt 中加上“并行使用至少 10 个 subagents” | 相同 |
| 使用更强模型 | `/model opus` | `/model` → `gpt-6.3-astra` |
| 单次重置周期内跑更多任务 | 大模型做规划，Sonnet subagents 执行具体工作 | 大模型做规划，Luna subagents 执行具体工作 |

[完整指南](zh-CN/guides/turn-it-up.md)（[EN](guides/turn-it-up.md)）详细说明了每项设置的开启、检查与关闭方式，以及哪些设置会产生额外费用。

## 核心原则

只把剩余 tokens 花在能留下**持久产出物**（durable artifact）的工作上：在额度重置之后，它依然以 commit、文档、明确决策或可复用资产的形式存在。

永远优先 **Outcome Maxxing**，而非单纯的 Token Maxxing。花 50 万 tokens 重新设计五个网站只是 Token Maxxing；把这 50 万 tokens 投入到一套经过验证、能够持续优化五十个网站的方法上，才是 Outcome Maxxing。

## 开箱即用的 Prompts

Meta prompt 往往会指向某个具体的 repo，而下面这些就是它最常给出的任务。第 1–11、22–24、27–36 和 70–75 号 prompt 均附有公开方法出处、社区工作流来源或实际运行者案例，并在适用处注明了证据边界（其中 70–75 同步自上游 `#37`–`#42`，为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号；`#37`–`#69` 见下方[本仓额外收录 Prompts](#本仓额外收录-prompts)）。第 12、15 和 16 号来自某次 AI 助手的回答，尚未在本 repo 中实测；欢迎提交包含真实来源或实测结果的 PR。过于小众或与其他条目重叠的 prompt 已归入 [zh-CN/archive/](zh-CN/archive/)（原文见 [archive/](archive/)），因此编号会有跳跃。

### X 平台收藏数最高

上游条目（`#1–#36`）中原帖收藏数（bookmarks）超过 1,000 的 prompts，按收藏数从高到低排列（本仓新增条目 `#37–#69` 另列于下方[本仓额外收录 Prompts](#本仓额外收录-prompts)）。每个页面均附有原帖链接与作者信息。数据采集于 2026 年 12 月 23 日。

| 收藏数 | # | Prompt | 发布者 | 你将获得 |
|---:|---|--------|--------|----------|
| 40,402 | 28 | [敢于“异想天开”](zh-CN/prompts/28-be-delusional.md)（[EN](prompts/28-be-delusional.md)） | [@poteto](https://x.com/poteto/status/2126754224843473374) | 超出你原本预期规模的大幅改进，并附带验证证据 |
| 25,673* | 29 | [同一个问题绝不纠正第二次](zh-CN/prompts/29-corrections-into-rules.md)（[EN](prompts/29-corrections-into-rules.md)） | [@trq212](https://x.com/trq212/status/2061907337154367865) | 从你反复给出的纠正中提炼出的持久化规则 |
| 22,612 | 11 | [找出隐式 State Machine](zh-CN/prompts/11-implicit-state-machines.md)（[EN](prompts/11-implicit-state-machines.md)） | [@Voxyz_ai](https://x.com/Voxyz_ai/status/2119444845890617507)，源自 [@steveruizok](https://x.com/steveruizok/status/2116552016218710389) | 隐藏生命周期图谱 + 由此引发的潜在 bug 清单 |
| 7,895 | 6 | [将历史记录提炼为可复用 Skill](zh-CN/prompts/06-mine-into-skill.md)（[EN](prompts/06-mine-into-skill.md)） | [@reach_vb](https://x.com/reach_vb/status/2058538305872949490) | 最小可用的 skill / CLI / subagent |
| 7,610 | 31 | [上线前安全检查](zh-CN/prompts/31-pre-launch-security-check.md)（[EN](prompts/31-pre-launch-security-check.md)） | [@suraj_sharma14](https://x.com/suraj_sharma14/status/2131313038560989213) | 常见安全漏洞报告，精确到文件、行号与修复方案 |
| 7,561 | 30 | [先做减法，直接删除](zh-CN/prompts/30-delete-first.md)（[EN](prompts/30-delete-first.md)） | [@Voxyz_ai](https://x.com/Voxyz_ai/status/2124548469540974596) | 更精简的代码库 + 待你拍板的存疑项清单 |
| 2,900* | 32 | [找出 Agent 都在等什么](zh-CN/prompts/32-agent-wait-audit.md)（[EN](prompts/32-agent-wait-audit.md)） | [@theo](https://x.com/theo/status/2136193757372686745) | 耗费在慢命令、轮询和系统休眠上的小时数 + 实测加速修复 |
| 1,805 | 4 | [代码考古](zh-CN/prompts/04-code-archaeology.md)（[EN](prompts/04-code-archaeology.md)） | [@emanueledpt](https://x.com/emanueledpt/status/2111457244311347691) | 模块图谱 + 有据可查的清理候选清单 |

\* 统计口径为整篇文章或整个帖子串（thread），该 prompt 是其中示例之一。第 32 号数据为约数，采集于 2026 年 12 月 24 日。

### 其他 Prompts

| # | Prompt | 你将获得 |
|---|--------|----------|
| 1 | [并行只读 Repo 审计](zh-CN/prompts/01-parallel-repo-audit.md)（[EN](prompts/01-parallel-repo-audit.md)） | 由多位专项评审员汇总去重后的按严重度排序 bug / 风险报告 |
| 2 | [修复单一明确范围的 Bug 类型](zh-CN/prompts/02-fix-bug-category.md)（[EN](prompts/02-fix-bug-category.md)） | 一份附带完成标准（definition of done）与验证结果的干净 PR |
| 3 | [测试债清理](zh-CN/prompts/03-test-debt.md)（[EN](prompts/03-test-debt.md)） | 补齐缺失的关键测试，并隔离 flaky tests |
| 5 | [从真实代码逆向生成 ADR](zh-CN/prompts/05-adrs-from-code.md)（[EN](prompts/05-adrs-from-code.md)） | 附带具体文件与 commit 引用的架构决策记录 |
| 7 | [Repo 维护清扫](zh-CN/prompts/07-repo-maintenance.md)（[EN](prompts/07-repo-maintenance.md)） | 分类整理后的 issues / PRs 清单 + 接下来最具价值的 5 项行动 |
| 8 | [大型遗留代码 Refactor](zh-CN/prompts/08-large-refactor.md)（[EN](prompts/08-large-refactor.md)） | 先出分阶段计划，再按步验证执行，每步一个独立 commit |
| 9 | [性能提速（Benchmark 优化循环）](zh-CN/prompts/09-benchmark-optimization-loop.md)（[EN](prompts/09-benchmark-optimization-loop.md)） | 经实测验证的速度提升 + 每个候选方案的完整实验账本 |
| 10 | [基于 Mutation Testing 的测试加固](zh-CN/prompts/10-mutation-test-hardening.md)（[EN](prompts/10-mutation-test-hardening.md)） | 经证实可捕获特定类型 bug 的强化测试 |
| 33 | [让你的 CI 更快、更省钱](zh-CN/prompts/33-faster-ci.md)（[EN](prompts/33-faster-ci.md)） | 按收益和风险排序的 PRs，附带各步骤优化前后耗时对比 |
| 34 | [删除从不捕获问题的无用测试](zh-CN/prompts/34-delete-useless-tests.md)（[EN](prompts/34-delete-useless-tests.md)） | 更精简、更快的测试套件，每项删除均附有充分理由 |
| 35 | [削减开销与用户等待时间](zh-CN/prompts/35-cut-costs-and-waits.md)（[EN](prompts/35-cut-costs-and-waits.md)） | 经第二个 agent 质疑后仍站得住脚的优化方案与小型 PRs |
| 36 | [将历史 Bug 转化为 CI 检查](zh-CN/prompts/36-ci-checks-from-past-bugs.md)（[EN](prompts/36-ci-checks-from-past-bugs.md)） | 在历史修复前一个 commit 上回放验证生效（成功拦错）的 CI 防护检查 |
| 70 | [分区域多轮审计并修复，直到不再发现新问题](zh-CN/prompts/70-audit-in-rounds.md)（[EN](prompts/70-audit-in-rounds.md)） | 逐个附带测试的 bug 修复 + 每个区域的轮次审计报告 |
| 71 | [测试你安装的 Skills 是否真的有用](zh-CN/prompts/71-test-your-skills.md)（[EN](prompts/71-test-your-skills.md)） | 基于自身已合并 PR 实测得出的每个 skill 的保留或移除结论 |
| 72 | [故意让 Agent 的工具故障，测出虚报成功](zh-CN/prompts/72-break-your-agents-tools.md)（[EN](prompts/72-break-your-agents-tools.md)） | 可复跑的故障注入测试 + 针对“失败却虚报成功”的修复 |
| 73 | [用 Swarm 并行跨多个 Repo 推进同一项升级](zh-CN/prompts/73-multi-repo-upgrade-wave.md)（[EN](prompts/73-multi-repo-upgrade-wave.md)） | 跨 N 个 repos/服务的隔离 worktree PRs + verifier 汇总表 |
| 74 | [用 TDD 分波次 Swarm 开发并由盲评 Verifier 验收](zh-CN/prompts/74-tdd-wave-swarm.md)（[EN](prompts/74-tdd-wave-swarm.md)） | 验收测试先行 + 经盲评 verifier 验收通过的分波次 commits |
| 75 | [并行构建端到端功能并配实时浏览器 Verifier 验收](zh-CN/prompts/75-fullstack-build-with-browser-verifier.md)（[EN](prompts/75-fullstack-build-with-browser-verifier.md)） | 并行 API/UI/文案开发 + 桌面端/移动端实时浏览器 QA 验收 |

面向你的网站与 agents：

| # | Prompt | 你将获得 |
|---|--------|----------|
| 12 | [UI 设计淘汰赛](zh-CN/prompts/12-ui-design-tournament.md)（[EN](prompts/12-ui-design-tournament.md)） | 对 8–12 个页面方案打分，将最佳创意融合为一个 PR |
| 15 | [为你的 Agent 构建 Eval Harness](zh-CN/prompts/15-agent-eval-harness.md)（[EN](prompts/15-agent-eval-harness.md)） | 每类任务能通过评估的最便宜模型与配置组合 |
| 16 | [客户旅程测试](zh-CN/prompts/16-customer-journey-testing.md)（[EN](prompts/16-customer-journey-testing.md)） | 多 persona 实测发现的体验卡点 + 修复 PR |

面向你的订阅方案本身，源自用户对自己用量的实测分析：

| # | Prompt | 你将获得 |
|---|--------|----------|
| 22 | [用量复盘：是什么吃掉了你的额度](zh-CN/prompts/22-usage-autopsy.md)（[EN](prompts/22-usage-autopsy.md)） | 消耗最高的 20 个会话、各自原因及可重复运行的分析脚本 |
| 23 | [按 API 费率核算你的月度用量](zh-CN/prompts/23-api-price-receipt.md)（[EN](prompts/23-api-price-receipt.md)） | 按模型和项目统计的等效 API 费用，与实际交付成果并列对比 |
| 24 | [夜间问题研究队列](zh-CN/prompts/24-overnight-question-queue.md)（[EN](prompts/24-overnight-question-queue.md)） | 清晨即可查看的 10 份调研报告，每份都可继续追问恢复对话 |

仅限 Claude：

| # | Prompt | 你将获得 |
|---|--------|----------|
| 27 | [审计你的 Agent Harness](zh-CN/prompts/27-claude-harness-audit.md)（[EN](prompts/27-claude-harness-audit.md)） | 排查为旧版 Claude 模型编写的过时变通逻辑，并附带建议 diff |

## 本仓额外收录 Prompts

| # | Prompt | 出处 | 你将获得 |
|---|--------|------|----------|
| 37 | [专业级视觉与交互作品深度打磨](zh-CN/prompts/37-professional-grade-iterative-polish.md)（[EN](prompts/37-professional-grade-iterative-polish.md)） | [@alexalbert__](https://x.com/alexalbert__/status/2135109365401309225) | 对照真实参考反复渲染打磨、经盲评独立 subagent 挑刺评审并附带终版核查报告的专业级视觉或交互作品 |
| 38 | [将所有 Agent 历史记录至少保留 6 个月](zh-CN/prompts/38-preserve-agent-history.md)（[EN](prompts/38-preserve-agent-history.md)） | [@theo](https://x.com/theo/status/2136193754206015597) | 覆盖所有机器上全部编码 Agent 配置的 6 个月以上历史留存设置，为后续审计与 Eval 打好地基 |
| 39 | [审计算力与资源瓶颈（COMPUTE WINS）](zh-CN/prompts/39-audit-compute-bottlenecks.md)（[EN](prompts/39-audit-compute-bottlenecks.md)） | [@theo](https://x.com/theo/status/2136193755938222190) | 按收益与风险排序的 `COMPUTE WINS` PRs，消除 CPU/RAM/算力瓶颈以支持更多 Agent 并行 |
| 40 | [10 倍性能优化狩猎（10WH）](zh-CN/prompts/40-10x-win-hunt.md)（[EN](prompts/40-10x-win-hunt.md)） | [@theo](https://x.com/theo/status/2136193758953976207)（受 [@tobi](https://x.com/tobi) 启发） | 通过独立 Opus 会话监督与 1–2 小时巡检循环，在独立 worktree 中实测交付的 `10WH` 性能优化 PRs |
| 41 | [将 Agent 历史失败记录转化为 Evals](zh-CN/prompts/41-history-into-evals.md)（[EN](prompts/41-history-into-evals.md)） | [@theo](https://x.com/theo/status/2136193760891724100) | 复现跨设备高频失败案例的本地 Claude Code 评测集，以及持续迭代提分后的 Prompts、Skills 与工具 |
| 42 | [深度代码库 Slop 审计（SLOP AUDIT）](zh-CN/prompts/42-slop-audit.md)（[EN](prompts/42-slop-audit.md)） | [@theo](https://x.com/theo/status/2136193762397438207) | 只读全量扫描并经反方 Agent 辩护去重后的 Slop 分类报告、可删行数、风险评估与顺带发现的真实 Bug |
| 43 | [批量清理无用 PR 与 Issue](zh-CN/prompts/43-clean-up-prs-and-issues.md)（[EN](prompts/43-clean-up-prs-and-issues.md)） | [@theo](https://x.com/theo/status/2136193765660610755) | 30 并发 Agent 全量审查、7 天维护者保护期、抽样审批后再批量关闭，并附带优先处理清单 |
| 44 | [系统性代码库架构降熵（`/goal`）](zh-CN/prompts/44-architecture-de-entropy-goal.md)（[EN](prompts/44-architecture-de-entropy-goal.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2126324185626734795) | 长程自治 `/goal` 架构治理循环：收敛平行实现、打造深模块、强制闭环删除旧代码并固化防回归检查 |
| 45 | [100 倍极限优化：三模型探索、证伪与执行流水线](zh-CN/prompts/45-100x-optimization-three-model-pipeline.md)（[EN](prompts/45-100x-optimization-three-model-pipeline.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2130126462825243134)（承接 [#28](zh-CN/prompts/28-be-delusional.md)） | `Gemini /swarm` 并行探索 → `Claude` 对照原始代码日志独立证伪 → `Codex` 落地 PR 的三模型流水线与 5 条目标变体 |
| 46 | [10 条高杠杆 Agent 深度思考与代码库审计 Prompt](zh-CN/prompts/46-ten-high-leverage-agent-prompts.md)（[EN](prompts/46-ten-high-leverage-agent-prompts.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2122268349707219333) | 覆盖第一性原理排障、反问对齐、二三阶推演、强反方证伪、Git 历史考古、认知成本评估、慢 PR 排查与系统性复盘的 10 条高频 Prompt |
| 47 | [产品体验（8 条原则）与苹果级动效审计（双 Prompt）](zh-CN/prompts/47-ux-and-motion-audit.md)（[EN](prompts/47-ux-and-motion-audit.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2125110224143171669) | 8 条产品体验原则审查 + 按“状态变化”全量排查苹果级动效，联动 Gemini 顾问与 GPT 上线前审查 |
| 48 | [12 步多模型蒸馏重写工作流（AIHOT 实战）](zh-CN/prompts/48-multi-model-distill-and-rewrite.md)（[EN](prompts/48-multi-model-distill-and-rewrite.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2104833264661987610)（[AIHOT](https://github.com/KKKKhazix/AIHOT)） | 跳过重构屎山：双模型并行蒸馏交接包、不看旧代码净室重写、跨模型逐行行为对拍与 6 小时线上影子系统彩排切流 |
| 49 | [三模型协作编排 `CLAUDE.md`（Claude + Gemini + Codex）](zh-CN/prompts/49-three-model-orchestration-claudemd.md)（[EN](prompts/49-three-model-orchestration-claudemd.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2124680457623425334)（[`agent-cast`](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast)） | 可直接复用的 `CLAUDE.md` 规则：Claude 总控、Gemini 盲测独立规划与文案顾问、Codex 独立模块开发与两级审查，以及将纠错转化为机械检查 |
| 50 | [每日「最近发展区」认知边界拓展 Prompt](zh-CN/prompts/50-daily-zpd-blind-spot-prompt.md)（[EN](prompts/50-daily-zpd-blind-spot-prompt.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2135563695250092493) | 基于个人历史记忆与维果茨基最近发展区理论的每日定时学习文章，附带可核实来源、去重记录与 3 道非开放性检验题 |
| 51 | [生产只读 MCP + 网页版 Pro 深度规划 → Codex 执行（额度套利）](zh-CN/prompts/51-readonly-mcp-pro-planning-to-codex.md)（[EN](prompts/51-readonly-mcp-pro-planning-to-codex.md)） | [@Khazix0918](https://x.com/Khazix0918/status/2100432539563569216) | 合规跨额度池工作流：用最小权限只读生产 MCP + GitHub 在 ChatGPT Pro 网页版完成深度规划，再 Add to Codex 低耗落地（周额度约 4%） |
| 52 | [存量代码库历史 Bug 防护爬坡与 3 个“大诉求” Prompt](zh-CN/prompts/52-brownfield-bug-guardrails-hillclimb.md)（[EN](prompts/52-brownfield-bug-guardrails-hillclimb.md)） | [@bcherny](https://x.com/bcherny/status/2136639215517786301) & [@viviancromwell](https://x.com/viviancromwell/status/2136634784550093103) | 面向大型存量代码库的过夜 CI 防护（类型/Lint 规则）Hill-climb Prompt + 3 条结果导向的长期维护大诉求 |
| 53 | [Claude Code 创建者的 2026 年底 12 条实战工作流](zh-CN/prompts/53-claude-code-2026-twelve-workflows.md)（[EN](prompts/53-claude-code-2026-twelve-workflows.md)） | [@bcherny](https://x.com/bcherny/status/2135821781680509089) | 云端 Projects、Auto Mode、嵌套 `.claude/skills/verify`、每周 Routines、`PRODUCT.md` / `DESIGN.md` / `SECURITY.md`、硬性数值优化目标与仓库落地模板 |
| 54 | [Anti-Slop 品味与设计决策日志](zh-CN/prompts/54-anti-slop-taste-decision-log.md)（[EN](prompts/54-anti-slop-taste-decision-log.md)） | [@trq212](https://x.com/trq212/status/2136923689232855137) | 实现期间持续记录所有 Prompt 未明说的品味与设计抉择，并在结束时连同备选方案一并输出供快速把关 |
| 55 | [6 步 Agent 规则与 Skills 瘦身审计（含 Codeword 阴性对照验证）](zh-CN/prompts/55-prune-agent-rules-and-skills-codeword-verify.md)（[EN](prompts/55-prune-agent-rules-and-skills-codeword-verify.md)） | [@HiTw93](https://x.com/HiTw93/status/2136827637171732903) | 先审后删 20%–30% 过时默认规则、分层迁移并用独立 Agent + Codeword Negative Control 校验，最后焊死常驻上下文体积上限 |
| 56 | [家庭多设备 AI Agent 自动化测试集群与 Lockfile 无人值守 CI/QA](zh-CN/prompts/56-multi-device-home-agent-test-fleet.md)（[EN](prompts/56-multi-device-home-agent-test-fleet.md)） | [@HiTw93](https://x.com/HiTw93/status/2122266871827398881) | 主力机与 macOS/iOS/Windows/Linux 24/7 测试集群分离、无障碍树 `ax tree` + `CGEvent` 操控、自托管 CI 预检与原子 `noclobber` 防撞锁 |
| 57 | [`autoresearch`：单指标过夜自治 Git 实验循环](zh-CN/prompts/57-autoresearch-single-metric-overnight-loop.md)（[EN](prompts/57-autoresearch-single-metric-overnight-loop.md)） | [@karpathy](https://x.com/karpathy/status/2030371219518931079) & [@tobi](https://x.com/tobi/status/2030771823151853938) | `program.md` 策略与目标实现分离：固定时间预算过夜跑 Git 实验循环，只保留刷新单一标量指标的 commit 并维护 `results.tsv` |
| 58 | [声明式成功标准与“先朴素正确、再保真优化”循环](zh-CN/prompts/58-declarative-success-criteria-naive-first-loop.md)（[EN](prompts/58-declarative-success-criteria-naive-first-loop.md)） | [@karpathy](https://x.com/karpathy/status/2015883857489522876) | 用声明式成功标准 + 朴素正确基线 + 测试/Browser MCP 闭环驱动长循环优化，内置反迎合、防膨胀与禁误删护栏 |
| 59 | [过夜 Persona 驱动的 `/dogfood` 自治打磨循环](zh-CN/prompts/59-overnight-persona-dogfood-loop.md)（[EN](prompts/59-overnight-persona-dogfood-loop.md)） | [@kieranklaassen](https://x.com/kieranklaassen/status/2059378058822635918) | 按 Compound Engineering（`Plan → Work → Review → Compound`）加载真实 Persona 与战略文档整夜实测打磨应用并沉淀测试 |
| 60 | [Loop 驱动的技术债清理与断点续跑 `checklist.md` 重构](zh-CN/prompts/60-loop-driven-checklist-debt-cleanup.md)（[EN](prompts/60-loop-driven-checklist-debt-cleanup.md)） | [@steipete](https://x.com/steipete/status/2063697162748260627) & [@0xSero](https://x.com/0xSero/status/2045762761842397368) | 落盘 `checklist.md` / `docs/refactor/` 债务追踪清单，配合定时 `/loop` 逐项验证推进并在报错时从最新 checkpoint 自愈 |
| 61 | [双模型规划查漏补缺、Tech Lead Subagent 编排与跨会话 Handoff](zh-CN/prompts/61-dual-model-tech-lead-subagent-handoff.md)（[EN](prompts/61-dual-model-tech-lead-subagent-handoff.md)） | [@dotey](https://x.com/dotey/status/2132331712168210781) | Fable 5.2 + GPT-6.3 Astra 双模型规划查漏补缺、主会话 Tech Lead 派单 `opus subagent`（`/autocompact 300k`）与跨会话 Handoff 交接模板 |
| 62 | [睡前开启 Codex 持续模式整夜构建完整配套应用](zh-CN/prompts/62-overnight-continuous-mode-app-build.md)（[EN](prompts/62-overnight-continuous-mode-app-build.md)） | [@vista8](https://x.com/vista8/status/2136981197972742645) | 面向 GPT-6.3 Astra / Codex 持续模式 8–12 小时无人值守构建跨平台/配套应用的启动规范与睡前检查清单 |
| 63 | [端到端 7 步多模态 3D 建模、绑骨、物理、特效与音效全流程](zh-CN/prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md)（[EN](prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md)） | [@op7418](https://x.com/op7418/status/2136314128528740462) | 基于 Blender + GPT-Image + Codex 音效生成的 7 阶段 3D 制作全流程 Prompt：360° 建模、双 UV、绑骨、动作、物理、体积散射特效与音效 |
| 64 | [土豆姐（`@poteto`）宏大目标四连：100 倍重写、砍半代码、Bug 转压测与隐性不变量证明](zh-CN/prompts/64-poteto-ambitious-targets-quartet.md)（[EN](prompts/64-poteto-ambitious-targets-quartet.md)） | [@poteto](https://github.com/cursor/plugins/tree/main/pstack)（整理：[@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631)，联动 [#28](zh-CN/prompts/28-be-delusional.md)） | Prompt `#1–#4`：100 倍性能重写、不破功能砍半代码、历史 Bug 转 Property/Fuzz 压测与隐性不变量证明，附官方 `pstack` Skills 直链 |
| 65 | [土豆姐（`@poteto`）动手前对齐与元提示词：防跑偏、补黑话、升深度与高管简报](zh-CN/prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md)（[EN](prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md)） | [@poteto](https://github.com/cursor/plugins/tree/main/pstack)（整理：[@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631)） | Prompt `#5–#9`：`/in-your-own-words` 防跑偏复述、`/reframe` 补专业术语、`/sharpen` 4 问拉深任务、`/bro` 说人话与 `/ketchup` 高管简报 |
| 66 | [土豆姐（`@poteto`）非编码日常自动化 4 步连招 + 社媒好案例落地彩蛋](zh-CN/prompts/66-poteto-non-coding-four-step-automation.md)（[EN](prompts/66-poteto-non-coding-four-step-automation.md)） | [@poteto](https://github.com/cursor/plugins/tree/main/pstack)（整理：[@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631)） | Prompt `#10–#13` + 彩蛋 A：目标先行 4 步非编码自动化（反向采访 → 锁执行倒流程 → 一次一问榨隐性经验 → 挑战升级并脚本化）+ 社媒案例落地 |
| 67 | [土豆姐（`@poteto`）以码代计划：多原型选型、双架构骨架、保真迁移与 Git 考古](zh-CN/prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md)（[EN](prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md)） | [@poteto](https://github.com/cursor/plugins/tree/main/pstack)（整理：[@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631)） | Prompt `#14–#16` + 彩蛋 B：`/arena` 多原型实测、`/architect` 双骨架三条铁律、连旧 Bug 一并保真的拆步迁移，以及 `/why` + `/how` Git 考古 |
| 68 | [土豆姐（`@poteto`）5 级铁证天梯：实测修 Bug、零水分 Code Review 与叫停打前提](zh-CN/prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md)（[EN](prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md)） | [@poteto](https://github.com/cursor/plugins/tree/main/pstack)（整理：[@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631)） | 5 级证据天梯 + Prompt `#17–#19`：先复现再修的三件套铁证、`/interrogate` 与 `/blast-radius` 实锤审查，以及连续两次失败立刻叫停打前提 |
| 69 | [土豆姐（`@poteto`）倒金字塔护栏：旧错焊进硬检查、除草删注释与 Anti-Slop 反讨好](zh-CN/prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)（[EN](prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)） | [@poteto](https://github.com/cursor/plugins/tree/main/pstack)（整理：[@double_burger_2](https://x.com/double_burger_2/status/2127323678656618631)） | 精力投入倒金字塔 + Prompt `#20–#22`：`/correct` 历史旧错焊死硬检查（必败验证）、`/no-comments` 除草删注释，以及 `/unslop` 去 AI 味与反讨好条款 |

## 大型与无人值守运行规则

- **先写计划。** 大多数订阅方案都有滚动约 5 小时的 rolling cap 以及每周限额，限额可能会在任务中途打断运行。先写好 `PLAN.md`，就能断点续跑，而不必推倒重来。
- **使用 worktree 或独立 branch。** 无人值守的改动绝不要直接落到你的主工作区。
- **使用工具 allowlist。** 将任务权限限制在读取、编辑和测试范围内，就能避免误删文件。
- **只提 PR，不自动合并。** 人工 review 才是关键所在。
- **阶段之间运行测试**，一旦失败立即停止。
- **善用更小的 subagents。** 把脏活累活（搜索、逐文件编辑、初筛 review）交给关闭了 fast mode 的小模型去跑；大模型只用于制定计划、验证发现和输出最终报告。
- **给每个 subagent 分配互不重叠的子任务。** 同一个问题上超过约 6 个 subagents 后，它们大部分都在做重复劳动。

关于夜间无人值守运行的延伸阅读：
[操作手册](https://trystandby.com/guides/run-claude-code-overnight) ·
[常见故障与修复](https://medium.com/@evekhm/running-claude-code-autonomously-overnight-what-breaks-and-how-to-fix-it-3bee3bd958b5) ·
[一夜产出 60 个 PR](https://www.developersdigest.tech/blog/12-tools-in-one-night-with-claude-code) ·
[spec-queue 运行器](https://github.com/igdutra/claude-overnight)

## 归档 Prompts (`zh-CN/archive/`)

以下 9 个 prompts 对应上游 `archive/` 目录（因场景偏小众或与其他条目重叠而被上游归档），此处一并完整保留并提供简体中文版：

| # | Prompt | 说明 |
|---|--------|------|
| 13 | [营收漏斗排查](zh-CN/archive/13-revenue-leak-investigation.md)（[EN](archive/13-revenue-leak-investigation.md)） | 排查现有流量未能转化为营收的流失点，并修复最严重的漏斗缺口 |
| 14 | [打造同品类单项最优产品](zh-CN/archive/14-best-in-class-challenge.md)（[EN](archive/14-best-in-class-challenge.md)） | 选定一个具体维度，让产品在该维度上做到同品类绝对领先 |
| 17 | [GTM 市场拓展研究](zh-CN/archive/17-gtm-research.md)（[EN](archive/17-gtm-research.md)） | 以做工程的严谨程度系统研究目标买家、获客渠道与潜在客户名单 |
| 18 | [历史视频库优化](zh-CN/archive/18-video-back-catalog.md)（[EN](archive/18-video-back-catalog.md)） | 挖掘值得翻红的常青旧视频，并制定有数据支撑的优化实验 |
| 19 | [项目组合投资委员会](zh-CN/archive/19-portfolio-investment-committee.md)（[EN](archive/19-portfolio-investment-committee.md)） | 像手握 100 万美元的投资委员会一样审视并裁决你的每个项目 |
| 20 | [改进“改进项目的机器”](zh-CN/archive/20-improve-the-machine.md)（[EN](archive/20-improve-the-machine.md)） | 把 tokens 投入到能让后续所有运行都更高效的跨项目复利系统上 |
| 21 | [将历史 Agent 会话转化为 Evals](zh-CN/archive/21-agent-trace-evals.md)（[EN](archive/21-agent-trace-evals.md)） | 将本地历史 agent 日志转化为私密评估集，验证配置改动是否真能消除旧错 |
| 25 | [重置日“神谕”清单](zh-CN/archive/25-reset-day-oracle.md)（[EN](archive/25-reset-day-oracle.md)） | 把最难但非紧急的重大问题留到每周额度刚重置时，用最高思考深度集中攻克 |
| 26 | [仅在额度富余时运行后台任务](zh-CN/archive/26-quota-gated-background-runs.md)（[EN](archive/26-quota-gated-background-runs.md)） | 搭建受额度门控的后台调度器，仅消耗原本会过期浪费的富余容量 |

## 参与贡献

跑出了值得大家借鉴的好任务？欢迎在 `prompts/` 下新增文件提交 PR，或者开一个 issue 附上你的 prompt、使用的工具以及实测前后的对比数据表。提交的任务必须能够留下持久产出物（durable artifact）。

新增条目或同步上游时，先检查编号是否与 `prompts/` 和 `archive/` 中的条目冲突，保留已发布的编号和路径。中文版在 `zh-CN/` 下沿用相同的目录和文件名。同步更新两份 README，并将两个版本的链接放在[任务索引](INDEX.md)的同一行。

## 来源

- r/codex — [额度重置前可以做什么的点子](https://www.reddit.com/r/codex/comments/1up0622/)
- r/codex — [大家都是怎么用掉重置前额度的](https://www.reddit.com/r/codex/comments/1uh20ru/)

视频演示即将上线 [CloudYeti](https://www.youtube.com/@CloudYeti)。
配套文章：[cloudyeti.io/blog](https://cloudyeti.io/blog)。

## License

MIT — 详见 [LICENSE](LICENSE)。
