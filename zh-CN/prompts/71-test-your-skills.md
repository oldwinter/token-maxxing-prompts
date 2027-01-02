> 🌐 [English Original](../../prompts/71-test-your-skills.md) · [返回中文主页](../../README.zh-CN.md)

# 71. 测试你安装的 Skills 是否真的有用

在历史已修复的 bug 上分别以“无 skill”和“逐个启用 skill”的方式回放实测，找出哪些 skills 值得保留、哪些反而拖后腿。

**直接复制粘贴：**

```
测一测我现在使用的 skills 和规则指令文件，到底有没有让我的编程 agent 在这个 repo 上表现更好。

1. 从最近已合并且自带测试的 PR 中挑选 10 到 15 个 bug 修复。每个任务都从修复前的那个 commit 起步，放在各自独立的 worktree 中；剥离之后的 git 历史，并对 agent 隐藏真实修复和对应的隐藏测试。
2. 先校验每道题：隐藏测试必须在应用真实修复前失败、在应用真实修复后通过；不符合条件的直接剔除。
3. 先在无 skills 状态下跑完每道题，再每次只加载一个 skill 跑完每道题。保持模型、effort 和 prompt 完全一致，每种配置各跑 3 次。
4. 从三个维度给每次尝试打分：隐藏测试与现有测试全部通过、lint 与 build 全部通过、以及一位不知道所用配置的新鲜 reviewer 会同意合并。同时记录每次消耗的 tokens。
5. 只有当不同配置间的差异明显大于重复运行自身的波动幅度时，才计为有效差异。

在全面开跑前，先跑完 1 道题，估算总用量并向我确认是否继续。

最后输出一张汇总表（配置、解决数、可合并数、tokens 消耗），并给每个 skill 一个明确结论：保留（keep）、移除（remove）或证据不足（not proven）。保存题目集和评测脚本以便我日后复跑。在我同意之前，不要改动我现有的任何配置。
```

**说明**

- 这条 prompt 非常耗 tokens：10 道题 × 3 种配置 × 每种跑 3 次就是 90 次 agent 运行。建议先从加载频率最高的两个 skills 开始测。
- [Prompt 15](15-agent-eval-harness.md) 帮你找出每类任务最便宜的可用模型；这一条帮你决定该删掉哪些 skills。

**出处**

- [X 上的 Soheil Feizi](https://x.com/FeiziSoheil/status/2133615160140992996)（2026 年 12 月 17 日）：RELAI 团队在 15 个来自已合并 PR 的真实 bug 上评测了 6 个热门 skills，结果在 24 组“skill + agent”组合中有 18 组的可合并修复数反而低于不加载任何 skill。
- 他们的开源工具 [agent-eval-loop](https://github.com/relai-ai/agent-eval-loop) 可以直接从你自己的 PR 生成这类 eval；完整方法论见[论文](https://arxiv.org/abs/2612.02506)。
- 同步自上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)（上游原编号为 Prompt `#38`，提交 [`112db64`](https://github.com/ravsau/token-maxxing-prompts/commit/112db647f0ab8074d7fa77b3c1b58ea284422159) / PR #2）；为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号为 `#71`。
- 局限性：15 个 bug 样本量较小，且该团队本身开发了其推荐的工具；论文也指出同一 agent 多次运行间的 merge-ready 结果波动很大。本条 prompt 的具体措辞尚未在本 repo 中实测。
