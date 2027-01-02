> 🌐 [English Original](../../prompts/73-multi-repo-upgrade-wave.md) · [返回中文主页](../../README.zh-CN.md)

# 73. 用 Swarm 并行跨多个 Repo 推进同一项升级

把同一项升级改动（依赖库升级、schema 变更、安全补丁或共享组件更新）同时扇出到多个 repos 或微服务中，每个目标独占一个 worktree 和一份 PR。

**直接复制粘贴：**

```
将下面这一项变更同步推行到列出的所有 repos 或服务中：
[描述具体的升级内容、目标版本或共享代码片段]

目标清单：
- [repo 或服务 1]
- [repo 或服务 2]
- [repo 或服务 3]

以并行 swarm 方式运行，每个目标分配一名独立 worker：

1. 在改动任何代码前，先写一份简短的 MIGRATION.md，列出准确变更内容、每个目标必须通过的 build 或测试命令，以及已知边界情况。
2. 为每个目标分别建立独立 branch 或 worktree，严禁在同一个 worker 中同时修改两个目标。
3. 每个 worker 仅在其负责的目标内应用升级、更新调用方或配置，并运行该目标的 build 与测试套件。若测试失败，就地修复或连同完整报错信息汇报 BLOCKED——严禁跳过测试。
4. 单独指定一名 verifier worker，对照 MIGRATION.md 逐一审查每份 diff，核查是否遗漏调用点、出现版本漂移或误改范围外文件。
5. 为每个通过验证的目标分别创建一份 draft PR（或保留一条干净的独立 branch）。未经我同意，不要 merge，也不要 push。

最后用一张汇总表收尾：目标、branch/PR、测试结果，以及所有受阻目标和精确阻塞原因。
```

**说明**

- [Prompt 8](08-large-refactor.md) 用于在单个遗留 repo 内分阶段做大型 refactor；这一条则把单一明确边界的变更横向并行扇出到多个 repos 或微服务。
- 当每个目标都已具备快速的本地 build 或测试命令时效果最好。

**出处**

- 改编自企业与社区的 Antigravity `/swarm` 多服务升级工作流（例如在隔离 worktrees 中跨数十个服务批量推进共享库或 API schema 升级，并配专职 `@verifier` 验收）。
- 同步自上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)（上游原编号为 Prompt `#40`，提交 [`4a78245`](https://github.com/ravsau/token-maxxing-prompts/commit/4a7824598b757b3c1c1a0047637cc9ea8b3252c6)）；为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号为 `#73`。
- 局限性：尚未在本 repo 中做基准实测；首次运行建议先限定在 3–5 个 repos，验证验收闸门可靠后再扩规模。
