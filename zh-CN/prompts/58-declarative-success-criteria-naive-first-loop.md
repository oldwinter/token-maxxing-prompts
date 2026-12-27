> 🌐 [English Original](../../prompts/58-declarative-success-criteria-naive-first-loop.md) · [返回中文主页](../../README.zh-CN.md)

# 58. 声明式成功标准与“先朴素正确、再保真优化”循环

> 出处：[X 上的 Andrej Karpathy (@karpathy)](https://x.com/karpathy/status/2015883857489522876)（2026 年 1 月 26 日 · 789 万浏览 · 40,730 点赞 · 36,849 收藏，本仓额外收录）。

将你指挥编码 Agent 的方式从命令式（一步步告诉它怎么做）彻底切换到**声明式成功标准（Declarative Success Criteria）**，配合**先写朴素正确基线、再在保持等价前提下优化**的双阶段策略与明确的**防翻车护栏**，让 Agent 借助测试与 Browser MCP 持续长循环自我推进，同时封堵大模型最常见的四类通病（暗自脑补假设、阿谀奉承、用 1,000 行写 100 行的活、顺手误删无关代码与注释）。

**Karpathy 核心原话摘录**

> *"Don't tell it what to do, give it success criteria and watch it go. Get it to write tests first and then pass them. Put it in the loop with a browser MCP. Write the naive algorithm that is very likely correct first, then ask it to optimize it while preserving correctness. Change your approach from imperative to declarative to get the agents looping longer and gain leverage."*
>
> （不要告诉它该做什么，给它成功标准然后看它自己跑。让它先写测试再去通过测试。把它放进带 Browser MCP 的闭环里。先写出大概率绝对正确的朴素算法，再让它在保持正确性的前提下进行优化。把你的方式从命令式转成声明式，让 Agent 跑更长的循环，从而撬动更大杠杆。）

**直接复制粘贴（声明式成功标准 + 防翻车护栏 Prompt）：**

```
目标与成功标准（声明式——实现路径由你自主决定）：
- 目标结果：<描述可观测行为、核心不变量或性能指标>
- 验证闭环：<用于判定“完成”的自动化测试、Benchmark 或 Browser MCP 检查>

执行协议：
1. 先暴露假设，禁止盲目迎合。动手写代码前，先列出你发现的所有歧义、隐含假设与权衡；如果我的前提有漏洞或存在更简单的替代方案，请直接提出反驳，绝不要顺着我说。
2. 先写测试与朴素基线。先编写覆盖所有成功标准与边界条件的自动化测试，再实现一个最简单、一眼就能确认正确的朴素（naive）算法并让全部测试通过。
3. 在保真前提下迭代优化。只有在朴素参考实现全部通过测试（涉及 UI 流程时还需通过 Browser MCP 端到端验证）之后，再开始优化性能、内存或体验——每次改动都重跑全量验证，证明优化版与朴素版行为严格等价。
4. 防膨胀与代码卫生护栏：
   - 100 行清晰代码能解决的问题，绝不要过度抽象写成 1,000 行。
   - 绝不要顺手修改或删除与本任务正交的无关代码、注释或文件。
   - 交付前清理掉所有临时脚手架、死代码与无用辅助函数。

持续循环直到所有成功标准干净通过，最后汇总朴素基线与最终优化版本的对比数据，以及仍需我拍板的开放假设。
```

**说明**

- **为什么“先朴素、再优化”能显著放大自治能力**：直接让 Agent 一步到位写高性能方案，很容易在隐蔽边界上引入连自己单测都漏掉的逻辑 Bug；先立住朴素参考实现，再用差分测试做等价校验，就等于给了 Agent 一台可靠的正确性裁判。
- **把防翻车护栏前置到指令层**：Karpathy 在 2026 年 1 月长文里指出，现代模型最容易栽在“遇到歧义不问直接猜、过度顺从错误前提、抽象过度膨胀、顺手误删旁路代码注释”四个坑上，直接写进 Prompt（或固化到 `CLAUDE.md` / `AGENTS.md`）能极大降低 Review 返工率。
- 可搭配 [Prompt 53（第 6 条：高层结果导向）](53-claude-code-2026-twelve-workflows.md) 与 [Prompt 57（`autoresearch` 单指标过夜循环）](57-autoresearch-single-metric-overnight-loop.md) 使用。

**出处**

- [X 上的 Andrej Karpathy (@karpathy)](https://x.com/karpathy/status/2015883857489522876)（2026 年 1 月 26 日 · 789 万浏览 · 40,730 点赞 · 36,849 收藏）。
- 完整保留原作者 Leverage 章节核心原话，并将 Leverage 与 Fallibility 要点浓缩为可直接粘贴的执行 Prompt。
- 局限性：最适合具备可执行测试、差分对拍或 Browser MCP 闭环的工程任务；纯审美/视觉打磨仍需结合真实参考图（参见 [Prompt 37](37-professional-grade-iterative-polish.md)）。
