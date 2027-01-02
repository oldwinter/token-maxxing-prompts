> 🌐 [English Original](../../prompts/74-tdd-wave-swarm.md) · [返回中文主页](../../README.zh-CN.md)

# 74. 用 TDD 分波次 Swarm 开发并由盲评 Verifier 验收

把新功能拆成多个小波次推进：同一波次内每个并行 worker 先证明测试失败再写实现，波次之间由独立盲评 verifier 仅凭 diff 与计划审查通过后才开启下一波。

**直接复制粘贴：**

```
在新 branch 上按严格的测试优先（test-first）切片分波次构建这项功能：
[描述功能需求及其所在模块]

1. 先写 PLAN.md。将工作拆分为 2 到 3 个波次、互不重叠的文件切片（同一波次内严禁两个 worker 修改同一文件）。在编写任何代码之前，先为每个切片写清 Given / When / Then 验收标准。
2. 暂停并让第二个只读 reviewer agent 审查计划，排查遗漏的边界情况、race conditions 或文件归属重叠。先修完 PLAN.md 再动工。
3. 针对每个波次，为每个切片在各自独立的 worktree 中启动一名 worker：
   - 先写验收测试并运行，证明测试是因为预期原因而失败。
   - 编写最小改动让测试通过。
   - 运行完整相关测试套件，并记录精确命令与输出。
4. 在开启下一波次之前，运行一名盲评 verifier agent——它只读 diff 和 PLAN.md，绝不读 worker 的对话历史。它负责核查每条验收标准都有真实测试覆盖，并尝试击穿边界条件。先修完所有被举证的缺陷，再启动 Wave N+1。
5. 将各波次 branches 合并进功能 branch 并运行完整测试套件。不要 merge 到 main，也不要 push。

最后输出一份逐波次汇总表：切片、失败测试证明、通过测试数，以及已修复的 verifier 发现项。
```

**说明**

- [Prompt 3](03-test-debt.md) 和 [Prompt 10](10-mutation-test-hardening.md) 用于加固已有代码；这一条把 TDD 变成并行构建波次之间的硬闸门。
- 将 `PLAN.md` 保留在 repo 中，这样即使中途撞上额度上限，也能干净地断点续跑。

**出处**

- 改编自社区的 Plan → Cross-Model Review → TDD `/swarm` 波次范式（包括 `r/google_antigravity` 上的开源 Antigravity swarm 工作流如 *Ignis Swarm*）。
- 同步自上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)（上游原编号为 Prompt `#41`，提交 [`4a78245`](https://github.com/ravsau/token-maxxing-prompts/commit/4a7824598b757b3c1c1a0047637cc9ea8b3252c6)）；为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号为 `#74`。
- 局限性：波次之间引入盲评 verifier 会带来额外的 token 开销；最适合计费、鉴权、state machines 或静默回归代价高昂的多文件功能。本条 prompt 的具体措辞尚未在本 repo 中实测。
