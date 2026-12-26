> 🌐 [English Original](../../guides/turn-it-up.md) · [返回中文主页](../../README.zh-CN.md)

# 调高设置

Prompt 决定做什么，下面这些设置决定 agent 在上面投入多少算力，以及你消耗订阅额度的速度。本指南于 2026 年 12 月 24 日对照官方文档核验（Claude Code 2.1.358、Codex CLI 0.177.4）。功能名称变化较快，如果某条命令失效，请直接点击链接查看最新文档。

建议从上往下依次调整，效果够用就停。步骤 1 到 4 会增加单个任务的 token 消耗；步骤 5 则会降低单个任务的成本，让你在同等额度下跑更多任务。

## 1. 提高思考深度（Effort）

更高的 effort 意味着模型在每一步行动之前和步骤之间都会思考更长时间。

| | Claude Code | Codex |
|---|---|---|
| 可选档位 | `low`、`medium`、`high`、`xhigh`、`max` | `low`、`medium`、`high`、`xhigh`、`max`、`ultra` |
| 调高档位 | `/effort xhigh`，或仅对当前会话使用 `/effort max` | `/model`，选定模型后点击 **More reasoning…** |
| 仅对单条 prompt 生效 | 在 prompt 中加入 `ultrathink` | 在 `/model` 中调高，用完后再调回 |
| 查看当前档位 | `/effort status` | `/status` |
| 恢复默认 | `/effort auto` | `/model`，选回较低档位 |

最新的 Claude 模型默认从 `medium` 起步，因此大多数人都有向上调整的空间。并非每个模型都支持全部档位。

文档：[Claude Code](https://code.claude.com/docs/en/model-config) · [Codex](https://learn.chatgpt.com/docs/models)

## 2. 让工具自动拆分任务

**Claude Code：ultracode。** Claude 会为每个大型任务规划一套工作流，并调度多个 agents 并行处理。

- 仅针对单个任务：在 prompt 中加入 `ultracode` 一词。
- 整个会话开启：`/effort ultracode`。关闭则运行 `/effort ultracode off`。
- 增加单次运行的 agent 数量：`/config workflowSizeGuideline=large`（50 个以下 agents）。默认值为 `medium`（10 个以下），Pro 方案默认为 `small`（5 个以下）。
- 实时查看各 agents 进度：`/workflows`。
- Pro 用户需先在 `/config` 中开启 dynamic workflows（动态工作流）。

**Codex：Ultra。** 在 `/model` → **More reasoning…** 中选择 **Ultra**。Codex 随后会自动使用 subagents 处理任务的各个独立部分。GPT-6 Luna 不支持此档位。

文档：[Claude Code workflows](https://code.claude.com/docs/en/workflows) · [Codex models](https://learn.chatgpt.com/docs/models)

## 3. 要求派出更多 Subagents

无需修改任何配置，在两款工具中都直接生效。把下面这段加到本 repo 任意一条 prompt 末尾即可：

```
并行使用至少 10 个 subagents。为每个 subagent 分配独立的目录、问题或假设，确保没有两个 subagent 在做重复的工作。随后，在最终汇报之前，让一个全新的 subagent 逐一尝试证伪每条发现。
```

把其中的 10 替换为你实际拥有的独立子任务数量。把 20 个 agents 派去干 5 块活，绝大多数都在互相重复劳动。

| | Claude Code | Codex |
|---|---|---|
| 默认并发上限 | 默认 64（内存 ≤ 4 GB 的机器为 32） | 由 Codex 自动选择默认值 |
| 调高并发上限 | `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS=100 claude` | 在 `~/.codex/config.toml` 的 `[agents]` 下设置：`max_concurrent_threads_per_session = 8` |
| 查看运行中的 subagents | `/tasks` | `/subagents` |

文档：[Claude Code](https://code.claude.com/docs/en/sub-agents) · [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## 4. 切换到更大的模型

- **Claude Code：** 使用 `/model opus`，或选用能力最强的 `/model fable`。Fable 在部分订阅方案下会额外计费，使用前请先核对你的方案说明。
- **Codex：** 运行 `/model`，若账号已开放权限则选择 `gpt-6.3-astra`。

## 5. 大模型统筹全局，小模型干具体活

这就是编排器（orchestrator）模式：大模型负责规划任务、派发工作与验收结果；更小、更快的模型负责代码搜索和简单修改。这样单个任务开销更低，重置前就能跑更多任务。

**Claude Code：** 先用 `/model opus` 设好主模型，然后将以下内容保存为 `.claude/agents/scout.md`：

```markdown
---
name: scout
description: 搜索文件并汇报发现，适用于所有代码检索与初筛 review。
model: sonnet
effort: medium
---
按要求执行搜索，每条发现都附上对应的文件路径和行号。不要修改任何文件。
```

**Codex：** 先用 `/model` 选好大模型，再向 `~/.codex/config.toml` 添加以下配置：

```toml
[agents]
default_subagent_model = "gpt-6-luna"
default_subagent_reasoning_effort = "high"
```

接着对任意一款工具说：“你担任 orchestrator。负责整体规划，将搜索和简单修改交给 subagents，由你自己亲自验收它们的结果。”

OpenAI 建议在主模型为 GPT-6.3 Astra 或 GPT-6.2 Sol 时，先让 subagents 使用与主模型相同的模型，因此长期改用小模型前，请先对比一下产出质量。

Claude Code 还提供了 advisor 功能（由第二个模型审查主模型的工作）。本指南未收录它，因为[该功能将于 2027 年 1 月 5 日在 Claude 订阅方案中下线](https://code.claude.com/docs/en/advisor)。

## 6. 让它持续运行

- **持续运行直到达成目标（两款工具通用）：** `/goal all tests pass and the lint is clean`。使用 `/goal clear` 停止。
- **定时循环执行（Claude Code）：** `/loop 30m <prompt>`。
- **同时并行跑多个任务：** 用 `claude -w <name>` 或 `codex --worktree` 为每个任务分配独立 worktree。

开始前请先阅读[大型与无人值守运行规则](../../README.zh-CN.md#大型与无人值守运行规则)。

文档：[Claude Code goals](https://code.claude.com/docs/en/goal) · [Codex long-running work](https://learn.chatgpt.com/docs/long-running-work)

## 哪些设置可能产生额外费用

以下设置可能会在订阅费之外另行扣费，或在未增加实际产出工作量的情况下更快耗尽额度。

| 设置项 | 实际效果 |
|---|---|
| Claude Code `/fast` | 无论套餐是否还有剩余额度，一律按 usage credits 计费 |
| Claude Code `/code-review ultra` | Pro 和 Max 方案提供 3 次免费运行，之后按 usage credits 计费；`/code-review max` 则计入套餐额度 |
| Codex `/fast` | 消耗套餐额度的速度提高到 2–2.5 倍，只换取更快响应，不增加实际工作量 |
| Usage credits（Claude） | 若开启，超额后任务会继续运行并按量扣费。可在[设置页](https://claude.ai/settings/usage)关闭 |
| Credits（Codex） | Codex 可能会消耗你账户中已有的 credits。请在 Settings → Usage 中关闭自动充值（automatic reload） |
| API keys（两款工具） | 按 token 计费。请改用订阅账号登录 |

单次大型运行就可能在 5 小时窗口重置前直接打光你的每周限额。启动前先在 Claude Code 运行 `/usage`，或在 Codex 运行 `/status` 检查余量。

文档：[Claude Code costs](https://code.claude.com/docs/en/costs) · [fast mode](https://code.claude.com/docs/en/fast-mode) · [Codex pricing](https://learn.chatgpt.com/docs/pricing) · [Codex speed](https://learn.chatgpt.com/docs/agent-configuration/speed)
