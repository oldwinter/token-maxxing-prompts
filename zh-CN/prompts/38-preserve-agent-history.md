> 🌐 [English Original](../../prompts/38-preserve-agent-history.md) · [返回中文主页](../../README.zh-CN.md)

# 38. 将所有 Agent 历史记录至少保留 6 个月

> 出处：[X 上的 @theo](https://x.com/theo/status/2136193754206015597)，出自其 [prompts 帖子串](https://x.com/theo/status/2136193752117252340)（2026 年 12 月 24 日，本仓额外收录）。

盘点并统一调整你所有机器上各类编码 Agent 的配置，确保会话历史至少保留 6 个月。这是一个很轻量、但能为后续所有日志审计与 Eval 提效铺平道路的基础动作。

**直接复制粘贴：**

```
遍历我所有机器上正在使用的编码 Agent 配置（如 Claude Code、Codex、Antigravity 等），确保它们全部至少保留 6 个月的历史记录。
```

**说明**

- 许多高杠杆的 Token Maxxing 工作流都强依赖数月积累的真实会话日志，例如 [Prompt 22](22-usage-autopsy.md)、[Prompt 32](32-agent-wait-audit.md)、[Prompt 34](34-delete-useless-tests.md)、[Prompt 39](39-audit-compute-bottlenecks.md) 和 [Prompt 41](41-history-into-evals.md)。
- 对于 Claude Code，请检查 `~/.claude/settings.json` 中的 `cleanupPeriodDays` 配置（建议设为至少 `180`）；其他 Agent 往往在各自的本地配置文件或数据库中控制留存周期与清理策略。
- 修改远端机器配置前，顺手确认磁盘剩余空间，并检查是否存在额外的系统级日志轮转 cron 任务在单独清理 Agent 目录。

**出处**

- [X 上的 @theo](https://x.com/theo/status/2136193754206015597)（2026 年 12 月 24 日）——引言：*“This one is light, but it's an easy W that helps the others in the future:”*（[原帖串](https://x.com/theo/status/2136193752117252340)）。
- 完整保留自 Theo 帖子串的独立 Prompt（本仓额外收录；此前仅在 [Prompt 22](22-usage-autopsy.md) 与 [Prompt 32](32-agent-wait-audit.md) 的说明中被一笔带过）。
- 局限性：尚未在本 repo 中实测验证，欢迎提交 PR 分享你的实测结果。
