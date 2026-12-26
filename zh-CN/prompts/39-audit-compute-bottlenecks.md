> 🌐 [English Original](../../prompts/39-audit-compute-bottlenecks.md) · [返回中文主页](../../README.zh-CN.md)

# 39. 审计算力与资源瓶颈（COMPUTE WINS）

> 出处：[X 上的 @theo](https://x.com/theo/status/2136193755938222190)，出自其 [prompts 帖子串](https://x.com/theo/status/2136193752117252340)（2026 年 12 月 25 日，本仓额外收录）。

从项目历史会话记录中挖掘受限于 CPU、内存与可用算力的卡点，优化代码库与本地工作流的资源消耗，并按收益和风险排序提交 PR，让同一台机器能够并行跑更多 Agent。

**直接复制粘贴：**

```
审计我在这个代码库中使用 Agent 的历史记录，找出受限于 CPU、内存和可用算力的瓶颈环节。我们要如何优化代码库和工作流，才能消耗更少的算力？为你找到的每一项优化分别提 PR，按收益大小和风险等级（高、中、低）排序，并在所有 PR 描述顶部标注 "COMPUTE WINS"。
```

**说明**

- 建议在开展大规模 Token Maxxing 任务之前优先运行这一条：压低单个 Agent 会话的 CPU 与内存占用，能直接放大你本机可同时承载的并行 worktree 与 subagent 数量。
- 与 [Prompt 32](32-agent-wait-audit.md)（审计慢工具调用与墙钟等待时间，即 `TOOL CALL WINS`）以及 [Prompt 22](22-usage-autopsy.md)（审计 token 消耗）关注维度不同，彼此互补。
- 依赖充足的历史会话记录，建议先完成 [Prompt 38](38-preserve-agent-history.md) 的历史留存配置。

**出处**

- [X 上的 @theo](https://x.com/theo/status/2136193755938222190)（2026 年 12 月 25 日）——引言：*“Do this one first, it will help your agents do more in parallel:”*（[原帖串](https://x.com/theo/status/2136193752117252340)）。
- 完整保留自 Theo 帖子串的独立 Prompt（本仓额外收录）。
- 局限性：尚未在本 repo 中实测验证，欢迎提交 PR 分享你的实测结果。
