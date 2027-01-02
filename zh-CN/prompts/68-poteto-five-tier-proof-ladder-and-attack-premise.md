> 🌐 [English Edition](../../prompts/68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [返回中文主页](../../README.zh-CN.md)

# 68. 土豆姐（`@poteto`）5 级铁证天梯：实测修 Bug、零水分 Code Review 与叫停打前提

> 原作者：**Lauren Tan (`@poteto`)** — 官方开源技能包：[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日 · 《扒完土豆姐一年 210 条帖和 8 篇长文，我整理出 22 条拿来就能用的 AI 提示词》，第 5/6 部分：Prompt `#17–#19`）。

用 AI 写代码最让人血压飙升的一句话，就是它信心满满地说“我已经修好了”，结果你一跑原地报错。`@poteto` 在 2026 年 11 月 29 日分享了她几乎百试百灵的作弊词——在提示词里顺手加上“**拿实测说话**”和“**用实际运行结果证明**”。她还在工程大会演讲中透露：她和同行每天消耗的算力里，**大约七成没花在生成代码上，全花在让 AI 自己跑验收上。**

在她开源的 [`blast-radius`](https://github.com/cursor/plugins/tree/main/pstack/skills/blast-radius) 技能里，AI 交上来的证据被明确划为 **5 个等级**，把人工逐行审代码压缩成十秒钟看铁证：

| 等级 | 证据形态 | 可信度 |
|---:|---|---|
| **第 1 级** | 嘴上保证（“看着没问题，应该好了”） | 毫无价值 |
| **第 2 级** | 指着某行代码推理（“你看第 42 行逻辑是对的”） | 依然不靠谱 |
| **第 3 级** | 严格类型检查或数学模型证明坏状态不可能发生 | 强结构保证 |
| **第 4 级** | 真实运行代码与测试套件，交出终端原始日志 | 已验证运行行为 |
| **第 5 级** | 启动真实产品按真实用户路径走完全程，交出前后对比录屏或性能追踪图 | 最高级别铁证 |

---

## 直接复制粘贴（中文原版 Prompt `#17–#19`）

### 17. 修 Bug 铁律：先复现再动手，交齐三件套前后铁证

- **直连 `pstack` 技能**：[`principle-prove-it-works`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-prove-it-works) · [`create-verification-skill`](https://github.com/cursor/plugins/tree/main/pstack/skills/create-verification-skill)

```
一切以实测结果为准，不要靠推理脑补。先实际运行程序，按真实使用路径把这个 Bug 稳定复现出来。如果确认能复现再动手修复，最后必须同时交给我三样证据才算完成：修之前的失败测试或报错记录、修之后的通过记录，以及修改前后的实测对比录屏或运行日志。
```

---

### 18. 让 AI 做 Code Review：只留真跑出来的实锤，没毛病就直说

- **直连 `pstack` 技能**：[`interrogate`](https://github.com/cursor/plugins/tree/main/pstack/skills/interrogate)（`/interrogate`）· [`blast-radius`](https://github.com/cursor/plugins/tree/main/pstack/skills/blast-radius)（`/blast-radius`）

```
试着把这次改动搞崩。你指出的每一条问题，都必须附上针对真实代码的运行实锤，比如一个跑失败的测试、一段复现脚本或实际报错输出。凡是你没实际运行验证过的猜测，包括命名风格、结构偏好和假设未来可能发生的风险，全部删掉不要写。如果确实没查出问题，直接说没有发现，没查出问题也是完全合法的结果。
```

最后一句“**没查出问题也是完全合法的结果**”极其管用。AI 审代码满嘴水评，往往只是觉得空手交卷不专业而硬凑建议；把退路留给它，水评立刻少八成。

---

### 19. 同一个错改两次还炸：立刻叫停，去打共同前提

- **直连 `pstack` 技能**：[`principle-attack-the-premise`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-attack-the-premise)

```
基于同一个思路连续两次修复都没过检查，立刻停手，不要再写第三次补丁。先用一句话把前两次修复共同默认的前提写下来，然后设计一个最直接的实验或观测去验证这个前提本身是不是错的。在前提被实测证实之前，禁止继续改代码。
```

专治 AI 陷入越改越烂的死循环：只要连续两次撞同一堵墙，八成是开头默认的前提本身就错了，再换写法也白搭。

---

## 说明与系列导航

- **理性看待形式化证明**：`@poteto` 也专门给数学校验降过温——哪怕用了 **TLA+** 这类严谨建模工具，它也只能证明你的代码符合你写的规矩，没法证明你定下的产品需求本身是对的。把架构约束、真机端到端实测与关键流程建模叠加使用才最稳。
- 可与 [Prompt #53（`.claude/skills/verify` 端到端自检）](53-claude-code-2026-twelve-workflows.md) 和 [Prompt #58（声明式成功标准）](58-declarative-success-criteria-naive-first-loop.md) 配合落地。
- **系列导航**：[#64 宏大目标四连](64-poteto-ambitious-targets-quartet.md) · [#65 动手前对齐与元提示词](65-poteto-pre-execution-alignment-and-meta-prompts.md) · [#66 非编码日常自动化](66-poteto-non-coding-four-step-automation.md) · [#67 以码代计划](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · **#68 5 级铁证天梯** *（本篇）* · [#69 倒金字塔护栏与去 AI 味](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)。

## 出处

- 方法论与技能作者：**Lauren Tan (`@poteto`)** — 官方开源 `pstack` 仓库：[github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)。
- 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日）；完整保留中文原版 Prompt 文本。
- 局限性：第 5 级铁证要求本地或沙盒里具备可供 Agent 真实启动和调用的运行环境与测试数据。
