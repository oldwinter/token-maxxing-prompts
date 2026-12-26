> 🌐 [English Original](../../prompts/07-repo-maintenance.md) · [返回中文主页](../../README.zh-CN.md)

# 7. Repo 维护清扫

分诊整理你一直拖着没看的积压任务——issues 与 PRs——并提炼出接下来最具价值的动作。派出并行 workers 可以迅速扫清庞大的积压队列。

**直接复制粘贴：**

```
对这个 repo 的 issues 和 PRs 做一次维护清扫。如果积压数量庞大，派出使用小模型的并行 workers 协助处理，再由你亲自复核它们的标记。

针对所有 issues 和开放状态的 PRs：
  - 识别重复项并将它们归组。
  - 标记出长期停滞、需要人工决策的陈旧条目。
  - 将仍然有效的条目按“价值 / 投入比”排序。

输出一份汇总分诊报告，并附上推荐的接下来 5 项行动。严禁自动关闭、合并或发表评论——只提建议，由我来拍板。
```

**说明**
- “严禁自动关闭任何内容”是核心护栏——它负责提案，你负责审批。

**出处**
- GitHub 调研了 500 多位开源维护者，询问他们最希望 AI 帮什么忙：issue 分诊与重复项检测高居榜首，且大家明确希望 AI“提建议而非擅自行动”。
  [GitHub Blog](https://github.blog/open-source/maintainers/how-github-models-can-help-open-source-maintainers-focus-on-what-matters/)
- Anthropic 在自家 repo 中为每个新建 issue 自动运行 Claude 检测重复项。
  [Workflow 文件](https://github.com/anthropics/claude-code/blob/main/.github/workflows/claude-dedupe-issues.yml)
- 局限性：未找到针对 PR 分诊的公开实证来源。
- Anthropic 的 repo 还会对连续 3 天无人提出异议的重复 issue 执行自动关闭（见[脚本](https://github.com/anthropics/claude-code/blob/main/scripts/auto-close-duplicates.ts)）。本 prompt 不会这么做：一次性清扫不存在公示异议期，因此仍由你亲自决定。
