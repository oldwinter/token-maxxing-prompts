> 🌐 [English Original](../../prompts/04-code-archaeology.md) · [返回中文主页](../../README.zh-CN.md)

# 4. 代码考古

> 相关原帖：[X 上的 @emanueledpt](https://x.com/emanueledpt/status/2111457244311347691)（1,805 收藏）。数据采集于 2026 年 12 月 23 日。

把 agent 指向 repo 中已经没人看得懂的角落。它有耐心通读每一个陈年 PR 和被遗忘的模块，而你没有。

**直接复制粘贴：**

```
对这个 repo 做一次代码考古。重点调查被忽视且最缺乏文档与认知的角落：最后修改时间最久远的模块、既没有测试也没有近期 commits 的代码，以及曾改变核心行为的已关闭/已合并 PRs。

输出以下三项：
  1. 模块图谱——每个主要模块的职责、依赖关系及其在系统中的角色。
  2. 有据可查的清理候选清单：dead code、重复逻辑、废弃实验代码、无人读取的配置项。每一项都必须附上文件路径和确凿证据（无调用方、已被 X 替代、最后修改于 <日期>）。
  3. 排查途中发现的任何令人意外或潜藏风险的地方。

不要删除或修改任何代码。本轮仅为测绘梳理，由我来决定删什么。
```

**说明**
- 明确限定只读。真正值钱的是这份地图，而不是贸然删除代码。
- 非常适合接手遗留代码库，或者面对几个月没碰过的老项目时运行。
- Agent 只能看到代码，看不到生产运行态。静态分析没有调用方的代码仍可能在运行时被触发——真正删除前务必对照生产日志核实。

**出处**
- Meta, SCARF：结合依赖图与运行时使用日志的自动化 dead code 清理系统。
  [Engineering at Meta](https://engineering.fb.com/2023/10/24/data-infrastructure/automating-dead-code-cleanup/)
- Google, Sensenmann：Google 内部的同类方法。
  [Google Testing Blog](https://testing.googleblog.com/2023/04/sensenmann-code-deletion-at-scale.html)
- [X 上的 Emanuele Di Pietro](https://x.com/emanueledpt/status/2111457244311347691)（2026 年 10 月 17 日）：一条在删除前先证明代码和测试确实未被使用的 Codex prompt。**1,805 收藏**（2026 年 12 月 23 日采集）。
- 局限性：Meta 和 Google 的方案是接入了生产日志的自动化流水线，而非 LLM agent。本 prompt 借鉴了它们的“证据优先”原则，而非底层工具链。
