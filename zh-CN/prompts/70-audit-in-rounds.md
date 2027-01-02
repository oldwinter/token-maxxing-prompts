> 🌐 [English Original](../../prompts/70-audit-in-rounds.md) · [返回中文主页](../../README.zh-CN.md)

# 70. 分区域多轮审计并修复，直到不再发现新问题

把产品拆成若干区域逐块审计、只修复能稳定复现的 bug，并持续多轮循环，直到连续两轮不再发现重要问题为止。

**直接复制粘贴：**

```
分轮次审计这个产品并修复你发现的 bug。不新增任何功能，也不删减任何现有功能。全程在独立的 audit branch 上操作。

首先把产品拆分为 3 到 5 个区域，并写明每个区域归属哪些文件。
随后，对每个区域循环执行以下轮次：

1. 挑选该区域的一部分，像真实用户那样实际操作它。同时尝试刁钻输入：超大项目、同时开两个窗口、操作中途取消、磁盘写满。
2. 逐一复现每个 bug。无法复现的只记为存疑项，不要动手修改。
3. 先写一个会失败的测试，再写修复代码。每个 bug 单独一个 commit。
4. 把完整 diff 交给一个未参与编写的新鲜 agent，让它举证本次修复遗漏或改坏的场景。一并修复这些遗漏，同样每个都补上对应测试。
5. 运行完整测试套件。绝不允许为了跑绿而跳过或放宽任何测试。
6. 把本轮结果写入该区域的报告：用户看到的现象、对应测试，以及任何性能改动前后的实测数字。

当某个区域连续两轮都没有发现新的重要 bug 时，该区域即告完成。把所有报告保留在 repo 中，这样即使触发我的额度上限也能断点续跑。

最后以一页总览收尾：已修复的 bug、未能验证的项、需要我拍板的决策，以及一份 30 分钟手工自测清单。不要 merge 到 main branch。
```

**说明**

- [Prompt 1](01-parallel-repo-audit.md) 只通读代码一次且不做修改；这一条会实际运行产品、修复发现的问题并反复迭代。
- 即使 tokens 吃紧也请保留第 4 步：在下方实战案例中，独立复核持续揪出了初版修复遗漏的边界情况。

**出处**

- 开源项目 Code-XR 的维护者 [@aMonteSl](https://github.com/Code-XR-Project/Code-XR/issues/1249) 于 2026 年 12 月在无人手测期间使用 Claude Code 跑了这套流程。[最终报告](https://github.com/Code-XR-Project/Code-XR/blob/audit/holidays-2026-12/docs/audit/2026-12-holidays/REPORT.md)记录了跨 5 个区域的 236 个问题；在含 70,138 个文件的项目中，VS Code 首次保存后的最长卡顿时间从 329 s 降至 0.06 s。
- 分区清单、先写失败测试以及“连续两轮无新问题即停止”的规则源自该项目的[审计规则](https://github.com/Code-XR-Project/Code-XR/blob/audit/holidays-2026-12/docs/audit/2026-12-holidays/README.md)；[单个区域的审计报告](https://github.com/Code-XR-Project/Code-XR/blob/audit/holidays-2026-12/docs/audit/2026-12-holidays/agents.md)展示了多轮独立评审过程。
- 同步自上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)（上游原编号为 Prompt `#37`，提交 [`112db64`](https://github.com/ravsau/token-maxxing-prompts/commit/112db647f0ab8074d7fa77b3c1b58ea284422159) / PR #2）；为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号为 `#70`。
- 局限性：仅来自单一项目，相关数字反映的是该项目自身情况；查阅该 epic 时维护者的手工测试尚未全部关闭。本条 prompt 的具体措辞尚未在本 repo 中实测。
