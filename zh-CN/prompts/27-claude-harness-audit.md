> 🌐 [English Original](../../prompts/27-claude-harness-audit.md) · [返回中文主页](../../README.zh-CN.md)

# 27. 审计你的 Agent Harness（仅限 Claude）

> 发现来源：[X 上的 @dani_avila7](https://x.com/dani_avila7/status/2128567822985146737)（847 收藏）。数据采集于 2026 年 12 月 23 日。

揪出那些当年为了迁就旧版 Claude 模型而写的变通补丁（workarounds）——换到新模型后，它们可能不仅毫无用处，还在白白烧你的 tokens。

**仅限 Claude。** 这是 Claude Code 的内置命令，专门审计你项目中调用 Claude 的相关代码。如果项目里没有任何地方调用 Claude，它会直接提示并停止。

**直接复制粘贴**（需 Claude Code 2.1.335 或更高版本，在项目根目录执行）：

```
/claude-api harness-audit
```

你会拿到一份报告：每条发现精确到文件与行号、一份建议 diff，以及逐项验证改动的检查计划。在动手修改任何代码前，它会先征求你的确认。

它会重点审查以下几类内容：

- 循环次数上限、超时设置和费用上限（spend caps）
- subagents 与多阶段 review 流程
- 上下文管理逻辑，如压缩（compaction）与重置
- 注入到工具返回结果或消息中的提醒提示词
- 会话启动时自动执行的代码

**说明**

- 适合那些你在模型外围自己写了封装代码的项目：基于 Claude API 或 Agent SDK 搭建的 agent、bot 或自动化循环。
- 如果你手里只有一份 `CLAUDE.md` 和几个 skills，请改跑 `/doctor prompt-audit`，它专门检查你的提示词指令里是否残留着面向旧模型的过时写法。
- 在实测验证前，把每一项“建议删除”都先当成待证假设。可以用 [Prompt 15](15-agent-eval-harness.md) 对比删前删后的表现。
- 最佳运行时机：刚把项目切换到新版 Claude 模型之后立刻跑一遍。

**出处**

- Anthropic，[Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，版本 2.1.335。
- 该命令底层执行的完整指令文档：
  [harness-audit.md](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/harness-audit.md)。
- 通过 [Daniel San 的帖子](https://x.com/dani_avila7/status/2128567822985146737)发现。
- 局限性：尚未在本 repo 中实测验证，欢迎提交 PR 分享你的实测结果。
