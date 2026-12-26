> 🌐 [English Original](../../prompts/08-large-refactor.md) · [返回中文主页](../../README.zh-CN.md)

# 8. 大型遗留代码 Refactor

充裕的 token 预算，是少数能让大型遗留代码 refactor 真正具备可行性的契机之一。

**直接复制粘贴：**

```
这是一个大型遗留代码库（约 <N> 行）。请提出一套面向未来的目标架构。
在动任何代码之前，先编写 PLAN.md：明确目标模块边界、迁移顺序以及潜在风险。只有在我批准计划之后，才在独立 branch 或 worktree 中按小步、可验证的方式分阶段推进。每完成一步都运行完整测试套件，测试全绿后再提交一个独立 commit。一旦任何步骤失败，立即停止并向我汇报。
```

**说明**
- 用量限额（usage cap）很可能在大型 refactor 中途叫停任务。有了 `PLAN.md` 和每步一个 commit，就能随时从断点平滑续跑。

**出处**
- OpenAI：先写计划文件，拆出小里程碑，并为每个里程碑配一条验证命令。
  [Long horizon tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex) ·
  [PLANS.md](https://developers.openai.com/cookbook/articles/codex_exec_plans)
- Anthropic：配合进度文件运行，每完成一个工作单元就做一次 git commit。
  [Harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Google：[Software Engineering at Google, ch. 22](https://abseil.io/resources/swe-book/html/ch22.html)
