> 🌐 [English Translation](../../prompts/61-dual-model-tech-lead-subagent-handoff.md) · [返回中文主页](../../README.zh-CN.md)

# 61. 双模型规划查漏补缺、Tech Lead Subagent 编排与跨会话 Handoff

> 出处：[X 上的宝玉 (@dotey)](https://x.com/dotey/status/2132331712168210781)（2026 年 12 月 14 日 · 5.4 万浏览 · 224 收藏）与[跨会话交接实战](https://x.com/dotey/status/2108072320317145306)（2026 年 10 月 8 日 · 4.5 万浏览 · 195 收藏，中文原创，本仓额外收录）。

一套兼顾方案质量、并发吞吐与长程连续性的三段式工作流：（1）双强模型独立出方案再互相查漏补缺；（2）把主会话严格定位为只管编排设计与验收的 **Tech Lead**，具体实现全部派给 `opus subagent`，并在运行期间持续往主会话排队塞新任务；（3）通过原生 Session 链接或通用 Handoff 文档，在 Codex、Claude Code 与其他 Agent 之间无缝续接上下文。

**直接复制粘贴（中文原版）：**

### 1. 双模型独立规划与查漏补缺

让 **Fable 5.2** 和 **GPT-6.3 Astra** 各自针对同一需求独立生成一份实施方案；挑选更强的一份，加上你的评审批注，再把另一份方案喂给它做查漏补缺，合并成最终执行方案（基于 `@dotey` 流程整理的通用复用模板）：

```
这是我对你这份方案的评审批注，以及另一个模型独立给出的替代方案。请交叉比对两份方案，查漏补缺、补齐遗漏的边界条件、权衡取舍，合并输出一份统一的最终实施方案。
```

### 2. Tech Lead 编排委派（开启 1M Context + `/autocompact 300k`）

在主会话中开启 1M Context Window 并设置 `/autocompact 300k`，让主会话只负责把控全局，具体编码交给 Subagent 并行跑（子任务执行期间可继续往 Tech Lead 会话里排新任务，平顺消耗重置额度）：

```
按照方案完整实施，注意你的职责是编排设计和验收，具体执行让 opus subagent 去做
```

### 3. 跨会话续接与通用 Handoff 交接

- **Codex**：直接复制原 Session 的 deeplink 粘贴到新会话中接力。
- **Claude Code（跨会话直接读取历史 Session）**：

```
Claude code 有一个 Session “【Session 在列表的名字】”，你读取一下
```

- **通用 Agent 交接文档（跨工具 / 跨额度池无缝移交）**：

```
把你手头的任务写一个 Handoff 文档交接一下，我要交给另一个 Agent，确保它能从你没做完的地方接手，能快速了解上下文。
```

**说明**

- **为什么“Tech Lead + Subagents + `/autocompact 300k`”极其适合大额度消化**：把繁琐的逐文件读写与调试隔离进 `opus subagent`，主会话的 Context Window 始终干净清爽，既能严格把关验收，又能持续排队派活不停机。
- **三种交接手段的适用边界**：同工具内优先用原生 Session deeplink（Codex）或直接指定 Session 名读取（Claude Code）；一旦要跨工具切换（例如 Claude Code 转 Codex，或在限额触顶后另起新 Worktree），就让当前 Agent 先写一份结构化 Handoff 文档再移交。
- 可对比参考 [Prompt 45（三模型探索、证伪与执行流水线）](45-100x-optimization-three-model-pipeline.md) 与 [Prompt 49（三模型协作编排 `CLAUDE.md`）](49-three-model-orchestration-claudemd.md)。

**出处**

- [X 上的宝玉 (@dotey)](https://x.com/dotey/status/2132331712168210781)（2026 年 12 月 14 日 · 5.4 万浏览 · 224 收藏）。
- [X 上的宝玉 (@dotey)](https://x.com/dotey/status/2108072320317145306)（2026 年 10 月 8 日 · 4.5 万浏览 · 195 收藏）。
- 完整保留原作者第 2–3 节全部中文原话 Prompt，并为第 1 节补充配套查漏补缺复用模板。
- 局限性：`/autocompact 300k` 与 1M Context 取决于具体 Claude Code 版本与订阅档位，若上下文阈值不同可按实际支持上限调整。
