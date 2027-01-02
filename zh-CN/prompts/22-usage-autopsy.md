> 🌐 [English Original](../../prompts/22-usage-autopsy.md) · [返回中文主页](../../README.zh-CN.md)

# 22. 用量复盘：是什么吃掉了你的额度

直接从你本机已有的日志里，找出烧掉你大部分订阅额度的会话，以及背后真正作祟的使用习惯。

**直接复制粘贴：**

```
读取我本机的 agent 会话日志（Claude Code 位于 ~/.claude/projects/**/*.jsonl），查出本周究竟是什么耗光了我的订阅额度。

1. 针对每条 assistant 消息，提取记录的 token 统计：input、output、cache writes 和 cache reads。按 message ID 和 request ID 去重。
2. 按会话汇总，排出开销最高的 20 个会话。针对每个会话，以日志为证据说明哪一项开销占主导及其原因：
   - 大体积会话闲置超过 cache 生命周期后又被恢复，导致整份上下文重新写入 cache
   - 每轮对话加载了过多的工具或 MCP servers
   - subagents 反复重读相同的文件
   - 超长的工具输出被直接贴回上下文
   - 为简单任务选了过高的 effort 或过贵的模型
3. 给出每种原因占总 token 消耗的比例，并明确标出分母。
4. 提出 3 项实测节省额度最多的改进措施，并给出下周在同一份报告里验证每项效果的方法。

保存分析脚本，方便我每周重复运行。只汇报日志能直接证明的事实；日志无法回答的部分请如实标明。
```

**说明**

- 这条 prompt 依赖历史日志留存。建议把 agent 的历史保留期至少调到 6 个月（Claude Code 在 `settings.json` 中配置 `cleanupPeriodDays`）。该建议来自 [Theo](https://x.com/theo/status/2136193754206015597)。

**出处**

- Johanna Larsson，[How to hit your Claude weekly limit](https://jola.dev/posts/how-to-run-out-of-usage)：一篇反讽风格的实战文章，精准点出了几个真正吃额度的黑洞，包括“恢复超长旧会话时无法复用热 cache”。
- 局限性：上述原因清单总结自该文章和我们自己的日志，并非学术研究结论。
