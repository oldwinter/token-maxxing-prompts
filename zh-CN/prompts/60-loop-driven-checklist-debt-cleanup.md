> 🌐 [English Original](../../prompts/60-loop-driven-checklist-debt-cleanup.md) · [返回中文主页](../../README.zh-CN.md)

# 60. Loop 驱动的技术债清理与断点续跑 `checklist.md` 重构

> 出处：[X 上的 Peter Steinberger (@steipete)](https://x.com/steipete/status/2063697162748260627)（2026 年 6 月 7 日 · 871 万浏览 · 19,888 点赞 · 14,260 收藏）与 [4 天端到端自构建循环](https://x.com/steipete/status/2065650561484267540)（2026 年 6 月 13 日），配合 [0xSero (@0xSero)](https://x.com/0xSero/status/2045762761842397368)（2026 年 4 月 19 日）的生产级 `/loop` 指令（本仓额外收录）。

告别一轮轮手敲指令催促 Agent 干活，转向**设计能自动驱动 Agent 的持久化循环（Loops）**：把所有债务项与重构步骤外化到磁盘上的 `checklist.md`（或 `docs/refactor/*.md`），再用定时 `/loop` 逐项推进、跑测试、更新进度与断点自愈，即便跨过 Context Window 压缩、额度重置或中途报错，也能一夜清理数千条 Lint/类型问题，甚至连续多日跑完大型迁移。

**Peter Steinberger 核心金句（原话）**

> *"You shouldn’t be prompting coding agents anymore. You should be designing loops that prompt your agents."*
>
> （你不该再亲自去 prompt 编码 Agent 了，你应该设计能够自动 prompt Agent 的循环。）

**直接复制粘贴：**

### 1. 生产级 `/loop` 断点续跑指令（完整保留自 [@0xSero](https://x.com/0xSero/status/2045762761842397368)）

```
/loop 45min please go over checklist.md find the next incomplete task, and see to it being completed, run tests and update the checklist and status with progress
```

```
/loop 30min continue our compression process based on checklist.md if it errors fix it from latest checkpoint
```

### 2. 债务清单建账与 Un-Slop 诊断 Prompt（[@steipete](https://x.com/steipete/status/2063697162748260627) 范式）

先跑一遍下面这条 Prompt 生成持久化清单（`docs/refactor/checklist.md`），随后即可挂上上面的 `/loop` 无人值守推进：

```
先通读整个代码库——暂时不要修改任何代码。现在你已经读完代码了，我们还能改进什么？（"now that you read the code, what can we improve?"）

请在 `docs/refactor/checklist.md` 中整理一份按优先级排序、支持断点续跑的任务追踪清单，覆盖：
- 高数量机械债务（Lint 报错、类型漏洞、废弃 API、死代码）
- 拖慢人类与 Agent 理解速度的结构性 Slop 与重复逻辑
- 勾选每项任务前必须通过的验证命令

把每一类问题拆分为小粒度、彼此独立、可单独验证的 `- [ ]` 勾选项，标明涉及文件范围，并在顶部维护状态与最新 checkpoint 记录——确保后续定时 `/loop` 每次唤醒都能直接拾取下一项未完成任务、跑完测试、干净 commit，并在遇到报错或额度重置时从最新 checkpoint 自动恢复。
```

**说明**

- **为什么落盘的 `checklist.md` 让循环牢不可破**：单会话超长任务最怕上下文压缩、5 小时滚动限额和偶发构建失败。把进度外化到 `checklist.md` / `docs/refactor/*.md` 后，每一轮 `/loop` 都变成了幂等状态机：读状态 → 做完下一个未勾选项 → 跑测试 → commit → 打勾更新 checkpoint。
- **真实战绩**：借助 `docs/refactor/*.md` + 循环驱动范式，Peter Steinberger 曾一夜清掉约 6,000 条 Lint 与类型问题，并跑通长达 4 天的端到端自构建循环（[`2065650561484267540`](https://x.com/steipete/status/2065650561484267540)）。
- **周期设置建议**：按单次任务的平均耗时与测试时间设定 `/loop 30min` 或 `/loop 45min`——既足够完整做完一个原子任务，又能在报错时迅速从最近 checkpoint 自愈。
- 可对比参考 [Prompt 8（大型遗留代码 Refactor）](08-large-refactor.md)、[Prompt 42（SLOP AUDIT）](42-slop-audit.md) 与 [Prompt 44（系统性架构降熵 `/goal`）](44-architecture-de-entropy-goal.md)。

**出处**

- [X 上的 Peter Steinberger (@steipete)](https://x.com/steipete/status/2063697162748260627)（2026 年 6 月 7 日 · 871 万浏览 · 19,888 点赞 · 14,260 收藏）；以及 [4 天自构建循环实录](https://x.com/steipete/status/2065650561484267540)（2026 年 6 月 13 日）。
- [X 上的 0xSero (@0xSero)](https://x.com/0xSero/status/2045762761842397368)（2026 年 4 月 19 日）——两条生产 `/loop` 指令原样保留。
- 局限性：务必在独立 Branch / Worktree 中运行，且强制每轮勾选前必须跑通自动化测试，避免错误状态跨轮次滚雪球。
