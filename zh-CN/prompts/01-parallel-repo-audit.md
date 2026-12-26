> 🌐 [English Original](../../prompts/01-parallel-repo-audit.md) · [返回中文主页](../../README.zh-CN.md)

# 1. 并行只读 Repo 审计

充裕 token 预算最物有所值的单一用法：派出多位只读评审员，每人拥有独立的 context window，各自专注排查一类问题。它们能挖出的问题远超单个 agent 通读整个 repo。

**直接复制粘贴：**

```
使用并行只读 subagents 审计这个 repository。为以下每个领域分别派出一名专项评审员，各自在独立的 context window 中使用小模型运行，严禁任何 subagent 修改文件：

  - 安全性（secrets 泄露、注入漏洞、鉴权缺失、不安全的反序列化）
  - 正确性 / 业务逻辑（错误行为、edge cases、差一错误 off-by-one）
  - 回归风险（近期变更破坏了已有行为）
  - 架构设计（过度耦合、边界违规、冗余死层）
  - 性能问题（N+1 查询、无意义内存分配、阻塞调用）
  - 测试覆盖（未覆盖的关键路径）

每位评审员将发现汇报给主线程。主线程对照真实代码逐一核实每条发现（无法复现或核实的一律剔除），完成去重，并输出唯一一份按严重度排序的报告：包含严重级别、file:line、问题原因以及最小修复方案。不要修改任何代码——本轮仅为只读审计。
```

**说明**
- 评审员数量控制在约 6 名以内，再多大多是在重复劳动。
- 要求主线程在汇报前核实每条发现——这能过滤掉“听起来像回事但实际不对”的噪音。
- 主线程务必保持使用大模型。核实环节最考验判断力，小模型在这里很容易出错。
- 生产就绪（production readiness）增强版：额外增加依赖项、无障碍性（accessibility）、云成本和故障恢复评审员，在所有 repo 上运行一轮，随后衔接 [Prompt 2](02-fix-bug-category.md) 修复排在最前面的问题类别。只出报告不行动不会改变任何现状。

**出处**
- Anthropic 为 Claude Code 打造的 Code Review 采用了相同架构：多个并行 agents 各司一类问题，再经由验证步骤剔除误报。
  [Code Review 文档](https://code.claude.com/docs/en/code-review) ·
  [Subagents 文档](https://code.claude.com/docs/en/sub-agents)
- OpenAI 的 Codex 文档也给出了“每个关注点一个 agent”的 review 示例。
  [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- 局限性：只要你让评审员找问题，哪怕代码本身没毛病，它往往也会硬凑几条。务必明确要求只报告会改变实际行为的问题。
  [最佳实践](https://code.claude.com/docs/en/best-practices)
