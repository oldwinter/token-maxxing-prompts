> 🌐 [English Original](../../prompts/52-brownfield-bug-guardrails-hillclimb.md) · [返回中文主页](../../README.zh-CN.md)

# 52. 存量代码库历史 Bug 防护爬坡与 3 个“大诉求” Prompt

> 出处：[X 上的 Boris Cherny (@bcherny，Anthropic Claude Code 创建者)](https://x.com/bcherny/status/2136639215517786301)（2026 年 12 月 26 日 · 28.4 万浏览 · 4,853 收藏）、[大型存量代码库补充转推](https://x.com/bcherny/status/2136982002243101156)（2026 年 12 月 27 日 · 22.2 万浏览 · 1,963 收藏），以及 [Vivian Cromwell (@viviancromwell)](https://x.com/viviancromwell/status/2136634784550093103)（2026 年 12 月 26 日 · 8.6 万浏览 · 930 收藏，本仓额外收录）。

将成熟存量代码库（brownfield codebase）的全部历史 Bug 与 Regression 转化为持久、低维护成本的 CI 防护护栏（通过夜间 Hill-climb 持续爬坡），并配套三条结果导向的“大诉求（Big Asks）”Prompt，把日常积压的维护债务变成持续自动执行的工程不变量。

**直接复制粘贴（Boris Cherny 存量代码库防护爬坡 Prompt）：**

```
查看过往的所有 Bug 和 Regression，并实现本可以拦截它们的 CI 检查。尽可能优先采用类型约束、Lint 规则等简洁检查手段。确保你的修复方案足够稳健，不会随着代码库演进而很快失效回归。持续 Hill-climb（爬坡迭代），直到找到本可以拦截 90% 历史线上故障的防护护栏。
```

**配套 3 个“大诉求（Big Asks）”（源自 [@viviancromwell](https://x.com/viviancromwell/status/2136634784550093103)）：**

```
1) 让每一项检查始终保持绿灯，只有在真正需要人工介入时才通知我。
2) 让网站上的每一个页面都在 1 秒内加载完成，并长期维持这个水准。
3) 通读整个 repo 里的每一份文档，修正所有已经与当前代码不一致的句子。
```

**实战经验与说明**

- **大型存量代码库的真实预期**：Boris 在 12 月 27 日的补充贴（*"A fun prompt to try on large brownfield codebases"*）中分享了亲测数据：*“Claude 很难真正做到 90%，但在 Claude Code 自己的代码库上跑完一夜，它相当轻松地就达到了 30%–40%。”*把目标定在 90% 能形成强有力的 Backpressure，防止 Agent 写完两条敷衍的 Lint 规则就提前收工。
- **优先静态类型与 Lint，少写脆弱单测**：结构化静态检查（严格类型系统、自定义 Lint / AST 规则、Schema 校验）在代码重构后依然有效，远比绑定某个历史 Bug 的脆弱单测更耐用。
- **与 [Prompt 36](36-ci-checks-from-past-bugs.md) 的互补关系**：Prompt 36 在 Boris 这段原文基础上叠加了 6 步严格复现验证流程（含保留最近 10 个 Bug 做盲测集与基线文件），并在一个 297 次 commit 的仓库里做了前后量化对拍；而本条（`#52`）完整保留了 Boris 简洁无束缚的原版 Hill-climb 提示词、Claude Code 仓库过夜实测反馈，以及 Vivian 配套的 3 条高频“大诉求”指令，非常适合直接配置成周期性 Routine。

**出处**

- [X 上的 Boris Cherny (@bcherny)](https://x.com/bcherny/status/2136639215517786301)（2026 年 12 月 26 日 · 28.4 万浏览 · 4,853 收藏）。
- [X 上的 Boris Cherny (@bcherny) 存量代码库实测补充](https://x.com/bcherny/status/2136982002243101156)（2026 年 12 月 27 日 · 22.2 万浏览 · 1,963 收藏）。
- [X 上的 Vivian Cromwell (@viviancromwell)](https://x.com/viviancromwell/status/2136634784550093103)（2026 年 12 月 26 日 · 8.6 万浏览 · 930 收藏）。
- 局限性：大型存量代码库跑一夜达到 30%–40% 拦截率已属出色；涉及外部配置、视觉微调或第三方状态的问题通常无法纯靠静态 CI 规则拦截。
