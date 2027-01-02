> 🌐 [English Original](../../prompts/53-claude-code-2026-twelve-workflows.md) · [返回中文主页](../../README.zh-CN.md)

# 53. Claude Code 创建者的 2026 年底 12 条实战工作流

> 出处：[X 上的 Boris Cherny (@bcherny，Anthropic Claude Code 创建者)](https://x.com/bcherny/status/2135821781680509089)（2026 年 12 月 23 日 · 12 篇长推，终篇 [`2135821804933611812`](https://x.com/bcherny/status/2135821804933611812) · 1,271 万浏览 · 82,816 点赞 · 170,641 收藏，本仓额外收录）。

Boris Cherny 在 2026 年底系统分享了他当下使用 Claude Code 的真实工作方式：彻底告别手忙脚乱地切本地终端标签页与逐行微操，转向云端 Projects、Auto Mode、嵌套式 `.claude/skills/verify` 端到端自检、每周定时 Routines、仓库级原则文档（`PRODUCT.md` / `DESIGN.md` / `SECURITY.md`）、硬性数值优化目标以及敢于提出“原本觉得太难”的系统级诉求。

**12 条核心工作流精要（整理自原帖全串）**

1. **95% 用 Projects + 5% 用 Slack Tag**：不再靠一堆终端标签页和多份本地 checkout 轮流“保姆式解除阻塞”。直接在 Claude 桌面端开几个 Projects 交付大任务（例如 *"build a local egress proxy"*），由 Claude 自主编排 Subagents，只在真正需要人拍板时冒泡求助；零碎任务用 Slack 里的 Tag。
2. **一切放到云端运行**：摆脱“笔记本不能合盖、手动清理旧 git worktree、并行 `tsc` 把电脑跑崩”的痛点，让 Claude 在云端无人值守连续跑几小时、几天甚至几周；本地会话只留给纯本机排查（如修 Wi-Fi、清硬盘）。
3. **全面开启 Auto Mode**：由第二个 Claude 自动审阅工具调用权限，彻底告别整天点 “yes, yes, yes”；遇到误拦的安全命令，用 `/permissions` 放行一次或永久放行即可越用越顺手。
4. **给 Claude 端到端自检能力（`.claude/skills/verify`）**：时隔一年依然最核心的一条——把验证手段（iOS simulator、Claude Chrome extension 或 Docker 服务启动方式）写进对应目录的 `.claude/skills/verify`（支持多份且可嵌套），让 Claude 自己点击、复现、修视觉与边界问题。
5. **大量使用定时 Routines**：每周自动无人值守跑常规维护——删除死代码、Fuzzing 找崩溃、内联已全量上线的实验代码、修 Flaky Tests、优化 CI 速度、压缩 Bundle 体积、同步过期文档。
6. **只给高层结果目标，不要过度规定步骤**：模型能力大幅跃升后，应像给强力同事派活那样描述目标，而不是手把手写死流程：
   - **反面示例（原话）**：`"audit every unit test in tests/unit/ and run them 5 times to find flaky tests. record results in results.txt. then start a new agent to check each result. then give me the list so I can confirm and tell you which tests to fix."`
   - **正面示例（原话）**：`"fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly."`
7. **接入真实工作 MCPs**：每次 Claude 没看到全局、判断跑偏时，反问“它缺了哪份我手里的上下文？”，把 GitHub、Datadog、Slack、BigQuery、Google Docs 等 MCPs 全部接进去。
8. **把产品、设计与安全原则写进代码库**：在仓库内维护 `docs/PRODUCT.md`、`docs/DESIGN.md`、`docs/SECURITY.md`。其中**威胁模型**（Threat Models）尤其重要——不写清楚安全边界，Claude 会按最坏情况假设，导致过度保守。
9. **自动化 Code Review、PR Stewarding 与审批**：让 Claude 接管代码审查、修 CI/单测并回应评审意见直至 PR 可合并（Stewarding）以及审批；可在 CI 中自动触发，或在会话里运行 `/code-review medium`（追求便宜快速可用 `low`）。
10. **用硬性数值目标驱动全方位优化**：结合第 4 条的端到端自检，给 Claude 明确的量化指标让它自主 Profiling 并迭代达标：
    - `"optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly"`（将 90 分位 CI 耗时优化至 5 分钟以内，并每周持续调优）
    - `"make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that"`（把点击蓝色按钮后的页面加载压到 500ms 以内，持续迭代测试直到达标）
11. **让 Claude 生成交互式讲解 Artifact 与视频**：接手陌生代码库或评审复杂系统设计时，让 Claude 生成交互式白板图解与讲解视频，既方便追问权衡细节，也可直接附在 Code Review 里与团队共享。
12. **敢于提出“你以为太难”的大任务**：Opus 5.6 能扛下的体量与 Opus 4 早已不在一个维度——不要只修一个测试，让它修完所有测试并长期维持全绿；不要只修一个 Bug，让它盯住反馈队列逐个修复并验证；不要只写一个小模块，让它设计并构建整套系统、只在关键架构决策点向你汇报。如果现在还搞不定，隔一两个月换新模型再试一次。

**直接复制粘贴（原帖实战 Prompt 与仓库落地模板）：**

### 1. 原帖高频结果导向 Prompt（中文译版，按需改写目标；英文原话见上文第 6、10 条或 [English Original](../../prompts/53-claude-code-2026-twelve-workflows.md)）

```
修复我们所有 Flaky Tests 的根因。直接利用 CI 历史数据定位不稳定用例，务必排查彻底，并配置为每周自动执行。
```

```
将 90 分位 CI 耗时优化到 5 分钟以内，并每周持续跟踪调优。
```

```
让我点击蓝色按钮后的页面加载时间降到 500ms 以内，持续迭代并端到端实测，直到稳定达标。
```

### 2. 一键落地模板（将工作流 #4、#5、#8 引入当前代码库）

```
审计当前代码库，为自主 Claude Code 工作流补齐核心基础设施：

1. 为每个核心应用/服务创建或升级嵌套的 `.claude/skills/verify` Skill，确保 Agent 无需人工辅助即可端到端完成构建、启动与验证（浏览器、模拟器、API 或 Docker）。
2. 基于真实代码与 Git 历史起草精炼高密度的 `docs/PRODUCT.md`、`docs/DESIGN.md` 与 `docs/SECURITY.md`——重点写清安全威胁模型（Threat Model），让 Agent 明确哪些安全风险真正关键，避免在低风险改动上过度保守。
3. 提议一组具体的每周定时 Routines（死代码清理、Flaky Tests 根因修复、CI 提速、Bundle 瘦身、文档同步），并为每项附上明确验收标准与可量化数值目标。

合并前先将拟新增的文件与 Routine 配置清单呈现给我审阅。
```

**说明**

- 第 6 条（用结果目标替代保姆式步骤）与 [Prompt 55](55-prune-agent-rules-and-skills-codeword-verify.md)（定期删减过时的微操规则）和 [Prompt 58](58-declarative-success-criteria-naive-first-loop.md)（Karpathy 声明式成功标准）高度呼应。
- 第 12 条（敢提大目标）与 [Prompt 28（敢于“异想天开”）](28-be-delusional.md)一脉相承：模型每隔几个月就会跨代跃迁，务必定期重新校准你敢交给 Agent 的任务上限。

**出处**

- [X 上的 Boris Cherny (@bcherny) 12 篇完整帖子串](https://x.com/bcherny/status/2135821781680509089) 至 [`2135821804933611812`](https://x.com/bcherny/status/2135821804933611812)（2026 年 12 月 23 日 · 1,271 万浏览 · 82,816 点赞 · 170,641 收藏）。
- 完整保留原帖核心引言与实操示例；仓库落地模板综合提炼自第 4、5、8 条工作流。
- 局限性：部分特性（Projects、Slack Tag、云端 Routines、内置 iOS simulator、`/code-review`）对应 2026 年底 Claude Code 产品形态，但底层工程范式同样适用于 Codex 等编码 Agent。
