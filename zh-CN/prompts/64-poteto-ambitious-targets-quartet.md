> 🌐 [English Edition](../../prompts/64-poteto-ambitious-targets-quartet.md) · [返回中文主页](../../README.zh-CN.md)

# 64. 土豆姐（`@poteto`）宏大目标四连：100 倍重写、砍半代码、Bug 转压测与隐性不变量证明

> 原作者：**Lauren Tan (`@poteto`)** — 官方开源技能包：[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日 · 《扒完土豆姐一年 210 条帖和 8 篇长文，我整理出 22 条拿来就能用的 AI 提示词》，第 1/6 部分：Prompt `#1–#4`）。

我们习惯给 AI 提小需求，其实是在延续手写代码时代的肌肉记忆。`@poteto` 专门指出，最害人的指令就是让 AI 做一个“最小、最快的临时修补”：因为 AI 极其擅长模仿代码库里已有的写法，你今天留一个凑合补丁，明天下一个进来的 Agent 就会把它当成项目标准照葫芦画瓢复制到全仓——就像花园里的杂草，看着无害，过几天就长满全院。

破局之道就是反其道而行之：直接喊出听起来“有点离谱”的大目标，逼着模型放弃缝缝补补，转向底层重写、激进做减法、Property Testing / Fuzz Testing 与形式化不变量验证。

---

## 直接复制粘贴（中文原版 Prompt `#1–#4`）

### 1. 性能卡顿、想逼出底层重写时（100x 性能重写）

- **关联 `pstack` 技能**：[`benchmark-checklist`](https://github.com/cursor/plugins/tree/main/pstack/skills/benchmark-checklist) · [`principle-redesign-from-first-principles`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-redesign-from-first-principles)
- **本仓关联条目**：[Prompt #28（敢于“异想天开”）](28-be-delusional.md) · [Prompt #9（Benchmark 优化循环）](09-benchmark-optimization-loop.md) · [Prompt #45（100 倍极限优化三模型流水线）](45-100x-optimization-three-model-pipeline.md)

```
把这段逻辑提速 100 倍。不要只做边角微调，从数据结构、计算路径或整体架构上找能带来数量级提升的方案。
```

客气地说“帮我优化一下”，AI 顶多改两行循环省几个百分点；直接喊 100 倍，就算最终天花板停在 15 倍，也已经比原来强出一整个档次。

---

### 2. 老项目越来越臃肿、想彻底瘦身时（不破功能砍半代码）

- **关联 `pstack` 技能**：[`principle-subtract-before-you-add`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-subtract-before-you-add) · [`principle-laziness-protocol`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-laziness-protocol)
- **本仓关联条目**：[Prompt #30（先做减法，直接删除）](30-delete-first.md) · [Prompt #44（系统性架构降熵）](44-architecture-de-entropy-goal.md)

```
在不破坏任何现有功能的前提下，删掉一半代码。找出所有死逻辑、重复封装和多余抽象，先做减法，列出清理方案。
```

AI 天生偏爱往上堆代码，很少主动删东西。强制它先做减法，不仅甩掉维护包袱，还能直接降低后续每个 AI 读取代码时面临的 Context Window 噪音。

---

### 3. 怕老问题反复复活、想建防护网时（历史 Bug 转 Property / Fuzz 压测）

- **关联 `pstack` 技能**：[`correct`](https://github.com/cursor/plugins/tree/main/pstack/skills/correct) · [`tdd`](https://github.com/cursor/plugins/tree/main/pstack/skills/tdd)
- **本仓关联条目**：[Prompt #36（历史 Bug 转 CI 检查）](36-ci-checks-from-past-bugs.md) · [Prompt #52（存量代码库历史 Bug 防护爬坡）](52-brownfield-bug-guardrails-hillclimb.md)

```
翻一遍我们历史上修过的所有 Bug，把每一个修过的坑都变成随机压力规则测试：定好必须成立的底线规矩，让机器自动生成大量极端和随机输入去撞代码，确保同类问题以后绝不复发。
```

普通单元测试只测你手写的一两个正常样例；Property Testing 和 Fuzz Testing 则是先把底线不变量定死（例如账户余额绝不能变负数），再让机器狂造几千组极端数据猛撞代码，专撞人脑想不到的边界漏洞。

---

### 4. 核心资金、状态切换或并发逻辑排雷时（隐性不变量证明与反例挖掘）

- **直连 `pstack` 技能**：[`create-formal-verification-skill`](https://github.com/cursor/plugins/tree/main/pstack/skills/create-formal-verification-skill) · [`statechart`](https://github.com/cursor/plugins/tree/main/pstack/skills/statechart)
- **本仓关联条目**：[Prompt #11（找出隐式 State Machine）](11-implicit-state-machines.md)

```
找出这段系统里所有没明说、但必须始终成立的隐藏底线规矩。逐条用严谨的逻辑模型去证明它，或者直接找出能打破这条规矩的反例。
```

大量线上事故都栽在“人脑默认成立、代码里却没写死”的隐性规矩上（比如同一笔订单绝不能扣两次款）。过去纯靠人工写 TLA+ 等数学证明成本极高，现在让 AI 协助建模并撞反例，投入产出比完全改写。

---

## 说明与系列导航

- **土豆姐 `@poteto` 22 条提示词全系列导航**：
  - **#64** 宏大目标四连（`#1–#4`）*（本篇）*
  - [#65 动手前对齐与元提示词（`#5–#9`）](65-poteto-pre-execution-alignment-and-meta-prompts.md)
  - [#66 非编码日常自动化 4 步连招 + 彩蛋 A（`#10–#13`）](66-poteto-non-coding-four-step-automation.md)
  - [#67 以码代计划：多原型选型、双骨架与保真迁移 + 彩蛋 B（`#14–#16`）](67-poteto-code-as-plan-prototypes-and-safe-migration.md)
  - [#68 5 级铁证天梯与叫停打前提（`#17–#19`）](68-poteto-five-tier-proof-ladder-and-attack-premise.md)
  - [#69 倒金字塔护栏、除草删注释与去 AI 味（`#20–#22`）](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)
- 实战落地时，建议搭配 [#28（敢于“异想天开”）](28-be-delusional.md) 中的实测基线护栏（3 次基准测速、禁止篡改测试、明确停止条件），确保大幅重构有据可查。

## 出处

- 方法论与技能作者：**Lauren Tan (`@poteto`)** — 官方开源 `pstack` 仓库：[github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)。
- 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日）；完整保留中文原版 Prompt 文本。
- 局限性：大幅重写目标应始终在独立 branch / worktree 下配合现有回归测试与实测 Benchmark 推进。
