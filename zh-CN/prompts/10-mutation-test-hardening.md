> 🌐 [English Original](../../prompts/10-mutation-test-hardening.md) · [返回中文主页](../../README.zh-CN.md)

# 10. 基于 Mutation Testing 的测试加固

代码覆盖率只能证明某一行“被执行过”，并不能证明这行写错时测试就会挂掉。这项任务专门找出你现有测试会漏放的 bug，再补写能精准拦住它们的测试。

**直接复制粘贴：**

```
针对某一类特定 bug 加固 <模块> 的测试：<例如：错误的边界检查 / 缺失的权限校验 / 货币金额舍入问题>。

  1. 仅围绕该类 bug 编写逼真的代码变异体（mutants），每个 mutant 只引入一处小改动。
  2. 剔除与原始代码行为完全等价的 mutant（equivalent mutants）。
  3. 用现有测试套件逐一跑每个 mutant，列出所有“侥幸存活”（即测试依然全绿）的 mutants。
  4. 针对每个存活的 mutant，编写一条在 mutant 上必然失败、在原始代码上必然通过的测试，并在两个版本上都实际运行加以证明。
  5. 只保留经过双向验证的测试。绝不要在代码中残留任何 mutant。

在独立 branch 上完成上述工作。最终报告：生成的 mutant 总数、存活数、新增测试数，以及未能击杀的存活 mutant 及其原因。
```

**说明**
- 务必限定为单一 bug 类别。如果说“针对所有 bug”，agent 会生成几百个毫无意义的琐碎变异体。
- 第 4 步是验证核心——没有真正在对应 mutant 上跑挂过的测试，什么也证明不了。
- 如果启用了 subagents，可以让小模型负责生成 mutants，把大模型留给第 2 步和第 4 步。

**出处**
- Meta, ACH（FSE 2025）：工程师指定 bug 类别，系统自动生成 mutants 并编写能够击杀它们的测试。
  [论文](https://arxiv.org/abs/2501.12862) ·
  [Engineering at Meta](https://engineering.fb.com/2025/02/05/security/revolutionizing-software-testing-llm-powered-bug-catchers-meta-ach/)
- 局限性：论文的实证范围仅限 Kotlin 中的单一 bug 类别（隐私合规）。论文同时指出，纯靠 LLM 过滤仍会漏掉不少等价变异体（equivalent mutants），因此存活列表仍需你亲自复核。
