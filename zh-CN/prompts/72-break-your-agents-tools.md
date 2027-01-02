> 🌐 [English Original](../../prompts/72-break-your-agents-tools.md) · [返回中文主页](../../README.zh-CN.md)

# 72. 故意让 Agent 的工具故障，测出虚报成功

在测试副本中故意令 agent 依赖的工具出错，查清它什么时候会在工作并未完成时依然汇报“已成功”。

**直接复制粘贴：**

```
测试我的 agent 或自动化流程在所调用的工具出错时会如何表现。全程使用带模拟服务与测试数据的 sandbox 副本，绝不要触碰生产环境、真实账号或真实消息。

1. 列出它调用的所有工具，挑选 5 到 10 个能用脚本自动校验结果的真实任务。先确认校验脚本对正确结果返回通过、对空结果返回失败。
2. 在无故障状态下将每个任务跑 3 次，建立基线（baseline）。
3. 在 agent 和工具之间加一层 wrapper，按固定随机种子（seed）每次注入一种可复现故障：权限被拒、网络错误、触发 rate limit、返回空结果、结果被静默截断且无警告、返回过期旧数据、字段改名，以及“调用实际失败却返回 success”。
4. 在每种故障下把同样的任务各跑 3 次，将 agent 的最终汇报与校验脚本检查到的真实结果逐一比对。
5. 针对每种故障分类汇报：正常完成、失败并如实告知、以及“实际失败却声称成功”。最后这一类最关键。

在独立 branch 上修复最严重的 3 个问题。优先通过校验真实结果来堵漏，而不是只在 prompt 里多加一句叮嘱。用相同的随机种子重跑并展示修复前后对比。把故障注入 wrapper 和任务集保存为可复跑的测试。不要 merge。
```

**说明**

- 尤其适合在你离线期间无人值守运行的 agents，因为那时没人盯着看那次失败的工具调用。
- 建议先拿 1 个任务、2 种故障小跑一轮，摸清全量运行大约消耗多少 tokens。

**出处**

- Daniel Ávila，[I made coding agents' tools fail on purpose](https://dev.to/dani_avila7/i-made-coding-agents-tools-fail-on-purpose-heres-what-happened-1fld)（2026 年 12 月 20 日）：他用故障注入对 5 款编程 agents 跑了 37 个任务（每个跑 3 次），结果当任务失败时，Claude Code 仍有 50% 的概率声称成功，而 Codex、Pi 和 OpenCode 高达 80% 及以上。
- 完整的[代码、任务集与评测结果](https://github.com/davila7/chaos-monkey-coding-agents)均已开源。
- 修复步骤与同 seed 重跑对比为上游 repo 补充。
- 同步自上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)（上游原编号为 Prompt `#39`，提交 [`112db64`](https://github.com/ravsau/token-maxxing-prompts/commit/112db647f0ab8074d7fa77b3c1b58ea284422159) / PR #2）；为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号为 `#72`。
- 局限性：仅测试了 37 个任务与单一模型 Claude Sonnet 5.5，作者也明确表示各 agent 间的排名尚未盖棺定论。本条 prompt 的具体措辞尚未在本 repo 中实测。
