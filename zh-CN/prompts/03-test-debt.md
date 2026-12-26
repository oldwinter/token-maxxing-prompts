> 🌐 [English Original](../../prompts/03-test-debt.md) · [返回中文主页](../../README.zh-CN.md)

# 3. 测试债清理

写测试是消耗剩余 tokens 的理想去处：价值高、风险低，产出物能长期留存。

**直接复制粘贴：**

```
对这个 repo 做一次测试债清理，按以下顺序执行：

  1. 绘制覆盖率地图：哪些关键路径完全没有测试？按爆炸半径（blast radius，即该函数出错会在生产环境造成多大破坏）排序。
  2. 为排名前列的未覆盖关键路径补写测试。必须写实质性断言，不要凑数写 smoke test；覆盖 edge cases，而不仅是正常路径（happy path）。
  3. 排查 flaky tests：将测试套件连续运行数次，标记出时过时挂的非确定性测试，并诊断根因（时序竞态、共享状态、执行顺序依赖等）。
  4. 留下一份按优先级排序的报告：新增了哪些测试、还有哪些关键路径未覆盖及其重要性，以及哪些 flaky tests 需要人工拍板处理。

最后运行完整测试套件并粘贴结果。
```

**说明**
- “按爆炸半径排序”可以防止 agent 专挑毫无意义的 getter 写测试来刷覆盖率数字。
- 往往单单是把 flaky tests 隔离定位出来，这一趟就已经回本了。
- 新增测试只有在“能通过构建、多次运行稳定通过、且确实增加覆盖率”时才保留——这也是 Meta 的 TestGen-LLM 所采用的过滤标准。

**出处**
- Meta, TestGen-LLM：由 LLM 编写的测试需先通过多层过滤器，才会呈现在工程师面前。
  [论文](https://arxiv.org/abs/2402.09171)
- Google Testing Blog：flaky tests 的成因与分诊处理方法。
  [2016](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) ·
  [2021](https://testing.googleblog.com/2021/03/test-flakiness-one-of-main-challenges.html)
- 局限性：“按爆炸半径排序”并无论文直接佐证，这部分是我们自行加入的经验规则。
