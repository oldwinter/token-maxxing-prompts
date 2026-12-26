> 🌐 [English Original](../../prompts/05-adrs-from-code.md) · [返回中文主页](../../README.zh-CN.md)

# 5. 从真实代码逆向生成 ADR

架构决策早就写在代码里了，只是没人把它们落成文档。这项任务负责把它们还原成架构决策记录（ADRs）。

**直接复制粘贴：**

```
为这个 repo 中已经做出但并不直观的架构选择编写 ADRs（Architecture Decision Records）。请直接从真实代码和 commit 历史中逆向还原。

每份 ADR 包含：标题（title）、背景（context）、决策（decision）、状态（status）与后果（consequences）。

规则：
  - 每份 ADR 必须引用其所依据的具体文件和 commits。
  - 如果代码和 commit 记录中找不到某个决策的原因，直接写明“原因未知（rationale unknown）”，切勿凭空编造理由。
  - 每份 ADR 保持精炼：描述的是“做了什么决策”，而不是逐行复述实现细节。
```

**说明**
- 代码只记录了“做了什么”，没写“为什么”。那份“原因未知”清单，正好就是你找知情同事当面核对的问题列表。

**出处**
- Michael Nygard 于 2011 年定义了 ADR 格式。
  [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- 关于用 LLM 从代码库和 commits 生成 ADR 的研究：
  [AgenticAKM](https://arxiv.org/abs/2602.04445) ·
  [ADRs from commits](https://arxiv.org/abs/2609.03721)
- 局限性：其中一项研究的评审者指出，LLM 生成的 ADR 往往过长且过于贴近实现细节。上述规则正是为此而设。
