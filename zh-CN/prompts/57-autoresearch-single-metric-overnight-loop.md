> 🌐 [English Original](../../prompts/57-autoresearch-single-metric-overnight-loop.md) · [返回中文主页](../../README.zh-CN.md)

# 57. `autoresearch`：单指标过夜自治 Git 实验循环

> 出处：[X 上的 Andrej Karpathy (@karpathy)](https://x.com/karpathy/status/2030371219518931079)（2026 年 3 月 7 日 · 1,120 万浏览 · 38,484 收藏 · [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch)），以及 Shopify CEO [Tobi Lütke (@tobi)](https://x.com/tobi/status/2030771823151853938)（2026 年 3 月 8 日 · 80.1 万浏览 · 4,514 收藏）与[后续分享](https://x.com/tobi/status/2032212536716578932)（[`davebcn87/pi-autoresearch`](https://github.com/davebcn87/pi-autoresearch)，本仓额外收录）。

将任何可量化的工程或机器学习优化问题改造成过夜自治研究循环：人类只负责迭代高层策略文档（`program.md`），AI Agent 在独立 Git 特性分支上按固定时间预算（例如每轮 5 分钟）持续跑实验——只保留严格刷新单一客观标量指标的 commit，任何退步立刻回滚，把每轮假设与结果记入账本，在你睡觉时无限循环推进。

**直接复制粘贴（可直接落地的 `program.md` / 过夜自治循环 Prompt）：**

```
我们正在独立 Git 特性分支上运行一套自治的 `autoresearch` 优化循环。

基础配置：
- 策略与规则文件（人类维护，你只读）：`<program.md>`
- 目标实现文件（由你全权迭代修改）：`<目标文件或模块>`
- 固定评估命令与单轮耗时上限：`<评估命令，例如单轮最多 5 分钟>`
- 单一客观标量指标（严格优化目标）：`<指标名与方向，如更低 val_bpb、更高 eval_score、更低 p95_ms>`
- 实验账本文件：`results.tsv`（字段：`commit`、`metric`、`delta`、`status`、`hypothesis`）

循环规则（无限执行，直到我叫停或运行预算耗尽）：
1. 先在干净分支上跑出基线（baseline）指标并记录。
2. 每次只提出一个聚焦、可证伪的假设——优先做干净的架构、算法或超参改进，而非脆弱的投机补丁。
3. 仅修改允许的目标实现文件，运行固定时间预算的评估命令，记录精确标量指标。
4. 严格按指标决定保留或回滚：
   - 若本轮结果严格优于历史最佳指标（且通过所有正确性不变量校验），则 commit 该改动并在 commit message 中写明假设与增幅，更新最佳分数，在 `results.tsv` 记为 `KEEP`。
   - 若指标退步、持平且未简化代码、运行崩溃或超时，立即 `git reset --hard` 回滚到上一个保留的 commit，并在 `results.tsv` 记为 `DISCARD`（或 `CRASH`）及失败教训。
5. 严禁修改评估脚本或对指标作弊。每轮结束不要停下来询问是否继续——先查阅 `results.tsv` 避免重复踩坑，然后自动启动下一轮实验。
```

**已验证实战战绩**

- **Karpathy 原版范式（`karpathy/autoresearch`）**：限定 Agent 只改单个 `train.py`，每次训练严格卡死 5 分钟 GPU 预算并以 `val_bpb` 唯一评判，一小时约跑 12 轮、一夜无人值守完成约 100 次完整实验。
- **Tobi Lütke 的跨领域实战（2026 年 3 月 8 日）**：将 `autoresearch` 迁移到 QMD 的查询扩展优化上，**8 小时连续跑完 37 轮实验**，质量分提升 **+19%**，硬生生让 **0.8B 模型反超 1.6B 模型**；随后社区进一步泛化为通用软件优化循环 [`pi-autoresearch`](https://github.com/davebcn87/pi-autoresearch)。

**说明**

- **双文件分工的杠杆所在**：人类不再亲自抠实现细节，而是每天早上读完 `results.tsv` 后专门打磨 `program.md`（研究品味、约束边界与搜索先验），把高阶思考沉淀成持续复利。
- **防范指标作弊（Reward Hacking）**：务必将评估 Harness 与测试数据设为只读（或在运行器中校验 checksum），杜绝 Agent 通过放宽断言来刷分。
- 可对比参考 [Prompt 9（性能提速 Benchmark 优化循环）](09-benchmark-optimization-loop.md) 与 [Prompt 40（10 倍性能优化狩猎 10WH）](40-10x-win-hunt.md)。

**出处**

- [X 上的 Andrej Karpathy (@karpathy)](https://x.com/karpathy/status/2030371219518931079)（2026 年 3 月 7 日 · 1,120 万浏览 · 38,484 收藏）；代码仓库 [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch)。
- [X 上的 Tobi Lütke (@tobi)](https://x.com/tobi/status/2030771823151853938)（2026 年 3 月 8 日 · 80.1 万浏览 · 4,514 收藏）；后续更新 [`2032212536716578932`](https://x.com/tobi/status/2032212536716578932) 及 [`davebcn87/pi-autoresearch`](https://github.com/davebcn87/pi-autoresearch)。
- 局限性：强依赖快速、确定、低噪声的单一评估指标——如果基准测试本身波动很大，爬坡循环会把统计噪声误当作真实提升提交进去。
