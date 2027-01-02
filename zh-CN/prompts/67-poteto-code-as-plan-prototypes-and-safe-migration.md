> 🌐 [English Edition](../../prompts/67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [返回中文主页](../../README.zh-CN.md)

# 67. 土豆姐（`@poteto`）以码代计划：多原型选型、双架构骨架、保真迁移与 Git 考古

> 原作者：**Lauren Tan (`@poteto`)** — 官方开源技能包：[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日 · 《扒完土豆姐一年 210 条帖和 8 篇长文，我整理出 22 条拿来就能用的 AI 提示词》，第 4/6 部分：Prompt `#14–#16` + 彩蛋 B）。

很多 AI 编程工具都主打“先写长计划”，让人在对话框里和 AI 来回磨一份几千字的技术方案。`@poteto` 直接给这种习惯泼了冷水：**写超长抽象计划书，往往只是一种假装很有进展的幻觉。** 文字方案看着严丝合缝，一落到真实代码里全是意外。

她的做法是**用代码来做计划**：与其在文档里空谈一小时，不如让 AI 同时做出两三个能跑起来的小原型，拿真实界面、真实耗时直接比着挑。更值得注意的是她在 2026 年的立场转变——3 月时她还很推崇让不同模型互喷做对抗式评审；到了 11 月她公开推翻了自己早年的做法，直言对着抽象方案或大段代码空口互喷大多在浪费算力，AI 最爱在空谈里吹毛求疵、编造现实中根本不会发生的边缘风险。把算力省下来跑原型、跑实测，划算得多。

---

## 直接复制粘贴（中文原版 Prompt `#14–#16` + 彩蛋 B）

### 14. 做新功能或交互选型：拒绝第一版，同时跑多套可运行原型

- **直连 `pstack` 技能**：[`arena`](https://github.com/cursor/plugins/tree/main/pstack/skills/arena)（`/arena`）· [`principle-exhaust-the-design-space`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-exhaust-the-design-space)
- **本仓关联条目**：[Prompt #12（UI 设计淘汰赛）](12-ui-design-tournament.md)

```
不要只给一套方案就开干。请针对这个功能先做出两三个不同思路的可运行小原型。凡是靠做实验就能验证清楚的开放问题，自己跑原型找答案，不要停下来问我；每个方案都跑起来并给我对比录屏、截图和实测数据，方便我直接二选一。
```

---

### 15. 跨模块大改前：先画两种代码骨架，按三条铁律二选一

- **直连 `pstack` 技能**：[`architect`](https://github.com/cursor/plugins/tree/main/pstack/skills/architect)（`/architect`）· [`principle-foundational-thinking`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-foundational-thinking) · [`principle-model-the-domain`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-model-the-domain)

```
在写具体实现代码之前，先顺着调用链摸清这次改动会牵连到的所有模块。然后画出两种不同的结构设计，只写核心数据类型、对外接口和模块边界，最后按三条标准二选一：每份状态只有一个主人、每件事只有一种标准做法、调用方需要知道的细节最少。如果写到一半发现到处都在打补丁或强行绕过类型检查，直接推倒重来，不要在烂骨架上硬补。
```

这三条选型铁律看着朴素，用在 AI 写代码上却极管用：AI 最怕一个仓库里同一件事有三种写法，一旦入口不唯一，代码库很快就会失控。

---

### 16. 换框架或大型重构：拆小步 + 连旧 Bug 都先原样保真

- **直连 `pstack` 技能**：[`principle-sequence-verifiable-units`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-sequence-verifiable-units) · [`figure-it-out`](https://github.com/cursor/plugins/tree/main/pstack/skills/figure-it-out)
- **本仓关联条目**：[Prompt #8（大型遗留代码 Refactor）](08-large-refactor.md) · [Prompt #60（Loop 驱动的 `checklist.md` 重构）](60-loop-driven-checklist-debt-cleanup.md)

```
把这个大型迁移拆成一批小而独立、每一步都能单独验证的小改动。每一步都必须配好界面或行为回归检查。最关键的一条硬要求：迁移完成后，最终表现必须和原来一模一样，哪怕原来就有的旧 Bug 也先原样保留，绝不要在迁移过程中顺手修改业务逻辑。
```

“连旧 Bug 都先原样保留”是踩过大坑的工程师才会定下的铁律。大迁移最怕一边搬家一边修东西，最后出了问题完全分不清是搬坏的还是顺手改坏的；把搬家和修 Bug 彻底拆开，每一步才心里有底。

---

### 彩蛋 B：Git 与文档考古——绝不看代码瞎猜历史原因

- **直连 `pstack` 技能**：[`why`](https://github.com/cursor/plugins/tree/main/pstack/skills/why)（`/why`）· [`how`](https://github.com/cursor/plugins/tree/main/pstack/skills/how)（`/how`）
- **本仓关联条目**：[Prompt #4（代码考古）](04-code-archaeology.md) · [Prompt #5（从真实代码逆向生成 ADR）](05-adrs-from-code.md)

动一段看不懂的老代码前，别让 AI 盯着源码脑补作者意图，顺手补这句让它翻 Git 档案：

```
不要看代码猜原因，去翻真实的提交记录、历史改动讨论和相关文档来回答为什么这里要这么写。直接引用原作者的话，把你自己的推测明确标成推测，记录里查不到的地方老实说查不到。
```

---

## 说明与系列导航

- 场景分工清晰：交互与新功能选型用 `#14`（`/arena`），跨模块重构边界用 `#15`（`/architect`），大型迁移零意外用 `#16`，动历史遗留代码前先跑彩蛋 B（`/why`、`/how`）。
- **系列导航**：[#64 宏大目标四连](64-poteto-ambitious-targets-quartet.md) · [#65 动手前对齐与元提示词](65-poteto-pre-execution-alignment-and-meta-prompts.md) · [#66 非编码日常自动化](66-poteto-non-coding-four-step-automation.md) · **#67 以码代计划** *（本篇）* · [#68 5 级铁证天梯](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [#69 倒金字塔护栏与去 AI 味](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)。

## 出处

- 方法论与技能作者：**Lauren Tan (`@poteto`)** — 官方开源 `pstack` 仓库：[github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)。
- 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日）；完整保留中文原版 Prompt 文本。
- 局限性：多原型方案前期会消耗 2–3 倍 tokens，适合用在不确定性高的交互或架构抉择，而非常规 CRUD。
