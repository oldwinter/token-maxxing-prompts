> 🌐 [English Original](../../prompts/09-benchmark-optimization-loop.md) · [返回中文主页](../../README.zh-CN.md)

# 9. 性能提速（Benchmark 优化循环）

跑多轮“测量 → 修改 → 再测量”的闭环。每一轮都很容易自动验证，但需要消耗较多算力——这正是富余容量大显身手的场景。

**直接复制粘贴：**

```
让 <目标，例如 /search 接口、项目 build、某个函数> 跑得更快。

在修改任何代码之前，先书面确定并冻结以下基线：
  - benchmark 命令与核心指标
  - 正确性门禁：<测试命令> 必须全部通过
  - 不可恶化的反向护栏指标：<例如峰值内存、测试用例数量>
  - 连续测量 3 次得到的基线数据，以及各次运行间的波动噪声

随后在独立 branch 上循环执行：
  1. 提出一条明确假设。
  2. 只针对该假设做一处改动。
  3. 先跑正确性门禁，再跑 benchmark。
  4. 仅当门禁通过且核心指标提升幅度超过波动噪声的两倍时才保留改动，否则立即 revert。

完成 <N> 轮后，或连续 3 轮无有效提升时停止。交付一份包含所有候选方案的实验账本：记录每轮假设、实测结果、保留还是回滚。每个保留的改动单独提交一个 commit。
```

**说明**
- 冻结 benchmark 是最关键的护栏。如果允许 agent 修改 benchmark，它就会去“优化数字”，而不是优化真正的代码。
- 实验账本中被回滚的方案同样很有价值——它能告诉你哪些方向已经证伪，下次别再踩一遍。

**实战报告**
- DHH 使用个人订阅在不到 10 美元等值的 tokens 内，将 Campfire 从 Rails 重写为 Rust。他的调优 prompt 只有一句：“Make it go faster”。实测 benchmark 显示每秒请求数（RPS）提升了 20 到 95 倍。不过他也坦言，生成的代码偏丑且代码量膨胀到原来的 6 倍。[原帖](https://x.com/dhh/status/2104811922348450056)
- 这么短的 prompt 之所以奏效，是因为现成的 benchmarks 已经摆在那里了。本 prompt 则会强迫 agent 先把 benchmark 建好。

**出处**
- Andrej Karpathy 的 autoresearch：固定预算、单一指标，有效则留、无效则弃。[autoresearch](https://github.com/karpathy/autoresearch)
- Google DeepMind 的 AlphaEvolve 是更早期的自动化评估器优化循环。[AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)
- 面向通用代码的开源实现：[autoloop](https://github.com/sweekuh/autoloop)
- 局限性：目前面向代码优化的报告结果均来自作者自测，尚无对照实验。
