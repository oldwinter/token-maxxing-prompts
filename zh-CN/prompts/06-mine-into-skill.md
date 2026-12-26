> 🌐 [English Original](../../prompts/06-mine-into-skill.md) · [返回中文主页](../../README.zh-CN.md)

# 6. 将历史记录提炼为可复用 Skill

> 相关原帖：[X 上的 @reach_vb](https://x.com/reach_vb/status/2058538305872949490)（7,895 收藏）。数据采集于 2026 年 12 月 23 日。

把你已经做过的工作沉淀成一个可以反复调用的工具。这会产生复利效应——之后的每一次会话都会更省时省 tokens。

**直接复制粘贴：**

```
回顾我近期的会话记录、已保存的记忆（memories），以及我在这个项目中对你做过的纠正。找出我重复次数最多的工作流——也就是那些我总在一遍遍重新解释或重新敲指令的事情。

然后为它构建“最小可用”的可复用版本：可以是一个 skill、一份 subagent 定义、一段 CLI 脚本，或是一条保存好的 prompt——哪种最合适就做哪种。要求：
  - 提炼的是通用模式，而不是只适用于某一次特例。
  - 文档清晰完备，我（或另一个新 agent）无需额外背景就能直接上手。
  - 做到能跑通的最小体积，不要搭框架，不要堆砌配置。

先向我展示你识别出的工作流及理由，再交付最终产出物。
```

**说明**
- 这是最划算的 token 投入之一：它会直接拉低未来每一次运行的成本。
- 务必强调“最小版本”——否则 agent 很容易给你造出一个过度设计的重型框架。
- 进阶版：把失败尝试、PR review 评论和人工纠正也一并纳入挖掘范围，并为每个 skill 配上几个已知正确输出的测试用例，这样以后修改 skill 时能立刻知道有没有改坏。配合 [Prompt 15](15-agent-eval-harness.md) 量化效果。

**出处**
- [X 上的 Vaibhav Srivastav](https://x.com/reach_vb/status/2058538305872949490)（2026 年 5 月 24 日）：一条更完整的 Codex prompt，用于把重复性工作转化为最小可用的 skill、subagent 或自动化脚本。**7,895 收藏**（2026 年 12 月 23 日采集）。
- Anthropic：让 agent 将自身成功的做法和常见失误沉淀为 skill。
  [Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- OpenAI：“让每个 skill 只专注做好一件事。”
  [Skills in ChatGPT and Codex](https://learn.chatgpt.com/docs/build-skills)
- 局限性：尚无公开来源对实际收益做过量化测量。
