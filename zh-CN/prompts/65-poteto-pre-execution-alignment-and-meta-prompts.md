> 🌐 [English Edition](../../prompts/65-poteto-pre-execution-alignment-and-meta-prompts.md) · [返回中文主页](../../README.zh-CN.md)

# 65. 土豆姐（`@poteto`）动手前对齐与元提示词：防跑偏、补黑话、升深度与高管简报

> 原作者：**Lauren Tan (`@poteto`)** — 官方开源技能包：[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日 · 《扒完土豆姐一年 210 条帖和 8 篇长文，我整理出 22 条拿来就能用的 AI 提示词》，第 2/6 部分：Prompt `#5–#9`）。

如果说宏大目标决定了上限，那开工前的对齐就决定了下限。顶尖模型如今在写作与编码上已经强过大多数人，但依然高频翻车，根因主要就两条：要么需求说得太糊涂，要么人一上来就把自己猜错的方案硬塞给了模型。

`@poteto` 把这件事定义为**管理一个比你更聪明的下属**：不要一上来就事无巨细地写冗长规范，而是反过来让 AI 用大白话复述理解、补齐你缺失的行业词库、按顶级行家标准把任务拉深、去掉黑话，并只在需要你拍板的地方汇报。下面 5 条指令无论写代码、做产品、写方案还是日常办公都能立刻用。

---

## 直接复制粘贴（中文原版 Prompt `#5–#9`）

### 5. 防跑偏起手式：用大白话重述我的目标与真问题

- **直连 `pstack` 技能**：[`in-your-own-words`](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words)（`/in-your-own-words`）

```
先别急着动手。用你自己的话、用大白话重述一遍：你觉得我想要达成的目标是什么，我实际想解决的问题又是什么？
```

`@poteto` 最顺手的用法是打开语音输入，像给刚入职的实习生交接工作一样一口气乱说十分钟，结尾补上这句。它能一箭三雕：把杂乱背景压成清晰问题单；立刻揪出 AI 盯错了哪个假问题；而且你没提前硬塞自己的猜测，不会把更聪明的模型带进沟里。

---

### 6. 跨行干活词穷时：先教我专业术语与跨行业类比

- **直连 `pstack` 技能**：[`reframe`](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe)（`/reframe`）

```
我缺乏描述这件事的专业词汇，只能凭感觉说个大概。请先从我给的材料出发，列出 8 到 12 个最能改变最终做法的行业专业术语，每个词用一句大白话解释清楚；再从两三个解决过类似难题的相邻行业里借用成熟概念，并说明哪些类比会失效；最后点出我漏掉但必须关心的盲区，用这些专业词帮我重写一遍需求。
```

正像 `@poteto` 所说：**你只能提示出你能想象到的东西。** 她做小游戏时完全不懂乐理，想要掌机芯片音色且能随场景无缝变奏的配乐与宣传短片，便直接向 AI 摊牌词穷，先让 AI 教专业词、出分镜草图再正式开工，成品质量立刻稳了。

---

### 7. 觉得问题提得太浅时：4 个问题按顶级行家标准拉深任务

- **直连 `pstack` 技能**：[`sharpen`](https://github.com/cursor/plugins/tree/main/pstack/skills/sharpen)（`/sharpen`）

```
我想要这个任务更深的版本，而不是更大的版本。在帮我重写提示词之前，先回答四个问题：
1. 这个领域的顶级行家遇到这件事，会做哪件我根本没提的事？
2. 他们会从哪份最原始的一手材料下手，而不是看别人消化过的二手总结？
3. 他们具体会用什么方法和工具？
4. 除了你和我之外，有什么客观证据能证明这件事做对了？
回答完之后，直接按这四点帮我重写提示词。凡是靠做实验能定输赢的细节，直接让执行方跑测试拿结果推荐；只有纯偏好类的选择留给我拍板。
```

与普通“帮我润色提示词”只会扩写废话不同，这条脱胎于 `/sharpen` 的指令专门把任务拉向一手原始材料、真实工具方法与客观验收标准。

---

### 8. AI 开始拽黑话、绕圈子时：说人话

- **直连 `pstack` 技能**：[`bro`](https://github.com/cursor/plugins/tree/main/pstack/skills/bro)（`/bro`）

```
把你刚才那段话重新说一遍。别用专业黑话，也别绕弯子，像一个正常人跟另一个人说话那样，把重点简明扼要讲清楚。
```

---

### 9. 并行开十几个会话切回来时：只报待拍板事项的高管简报

- **直连 `pstack` 技能**：[`ketchup`](https://github.com/cursor/plugins/tree/main/pstack/skills/ketchup)（`/ketchup`）· [`ketchup-video`](https://github.com/cursor/plugins/tree/main/pstack/skills/ketchup-video)

```
把从我上一条消息之后发生的所有事情，用高管简报的方式给我快速同步一遍。如果有需要我拍板的待办，直接给出足够我做决定的背景信息；你自己能搞定的事别列出来烦我。
```

同时推进十几个并行项目时，精髓全在后半句：只汇报需要人拍板的决策并配齐上下文，不倒流水账。

---

## 说明与系列导航

- 本篇 5 条指令与官方 [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) 中的 5 个高频技能一一对应（`/in-your-own-words`、`/reframe`、`/sharpen`、`/bro`、`/ketchup`）。
- 可与 [Prompt #46（10 条高杠杆深度思考与审计 Prompt）](46-ten-high-leverage-agent-prompts.md) 搭配使用，在开工前完成问题重构与二阶推演。
- **系列导航**：[#64 宏大目标四连](64-poteto-ambitious-targets-quartet.md) · **#65 动手前对齐与元提示词** *（本篇）* · [#66 非编码日常自动化](66-poteto-non-coding-four-step-automation.md) · [#67 以码代计划](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [#68 5 级铁证天梯](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [#69 倒金字塔护栏与去 AI 味](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)。

## 出处

- 方法论与技能作者：**Lauren Tan (`@poteto`)** — 官方开源 `pstack` 仓库：[github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)。
- 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日）；完整保留中文原版 Prompt 文本。
- 局限性：通用对齐提示词的效果高度依赖你是否先提供了真实原始背景或素材。
