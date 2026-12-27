> 🌐 [English Edition](../../prompts/69-poteto-inverted-guardrail-pyramid-and-anti-slop.md) · [返回中文主页](../../README.zh-CN.md)

# 69. 土豆姐（`@poteto`）倒金字塔护栏：旧错焊进硬检查、除草删注释与 Anti-Slop 反讨好

> 原作者：**Lauren Tan (`@poteto`)** — 官方开源技能包：[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日 · 《扒完土豆姐一年 210 条帖和 8 篇长文，我整理出 22 条拿来就能用的 AI 提示词》，第 6/6 部分：Prompt `#20–#22`）。

靠前面的方法跑顺手后，很快会撞上最后一个瓶颈：**AI 产代码太快，你每天都在重复纠正它犯的同一批小毛病**——今天提醒一遍，明天开新会话它全忘了。

`@poteto` 画了一张极其直观的**精力投入倒金字塔**。大多数人把时间花反了，累死累活守在最底层逐行人工审改动、把文字规则文档越写越厚；她正好反过来，把绝大部分精力砸在最顶层——越往上越硬、越省算力、越一劳永逸：

| 优先级 | 护栏层级 | 杠杆价值 |
|---:|---|---|
| **1（最高）** | **代码架构与强类型** | 让错误写法根本写不出来、编译即拦死 |
| **2** | **自动检查、Lint 规则与测试** | 机器零边际算力拦错，且报错信息直接教正确写法 |
| **3** | **极简文字规则（`AGENTS.md` / `CLAUDE.md`）** | 只留机器实在拦不住、必须靠判断的事 |
| **4（最低）** | **人工逐行 Code Review** | 最后兜底，绝不当主力防线 |

她甚至用自动检查把团队项目里 **99% 的代码注释**都封杀了：在她眼里，一大段解释“这里为什么临时凑合一下”的长注释就是一份烂代码自首书——不仅很快过时，还会教坏下一个进来读代码的 AI。如果一段代码非得靠注释才能看懂，正解是改个好名字或者补个测试。

---

## 直接复制粘贴（中文原版 Prompt `#20–#22`）

### 20. 翻旧账治本：把 AI 反复踩的坑直接焊进硬检查（并拿旧错必败验证）

- **直连 `pstack` 技能**：[`correct`](https://github.com/cursor/plugins/tree/main/pstack/skills/correct)（`/correct`）· [`principle-encode-lessons-in-structure`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-encode-lessons-in-structure) · [`no-prose`](https://github.com/cursor/plugins/tree/main/pstack/skills/no-prose)（`/no-prose`）
- **本仓关联条目**：[Prompt #29（同一个问题绝不纠正第二次）](29-corrections-into-rules.md) · [Prompt #36（历史 Bug 转 CI 检查）](36-ci-checks-from-past-bugs.md) · [Prompt #52（存量代码库历史 Bug 防护爬坡）](52-brownfield-bug-guardrails-hillclimb.md)

```
请翻阅我最近的聊天记录、代码评审意见和历史提交，把 AI 在这个项目里反复犯的同类错误整理出来。每一类重复出现两次以上的坑，都按从硬到软的顺序想办法彻底堵死：优先靠调整架构消除，其次用强类型限制，再其次写一条报错里直接写明正确替代写法的自动检查规则，然后是行为测试，文字规则放到最后。最关键的一步：每一条新加的检查规则，必须拿历史上真踩过的旧错误代码跑一遍，亲眼证明它能拦住报错才算验收通过。
```

新规则必须拿真实历史旧错跑一次**必败测试**：如果一条 Lint 规则跑起来顺滑得连旧坑都拦不住，大概率压根没生效。

---

### 21. 像除草一样清理无用注释、临时补丁与禁用检查逃生舱

- **直连 `pstack` 技能**：[`no-comments`](https://github.com/cursor/plugins/tree/main/pstack/skills/no-comments)（`/no-comments`）

```
扫描这个仓库里所有解释临时变通方案的注释、无用废话注释以及强行关闭检查的标记。给我一份清理计划：哪些是掩盖烂设计的临时补丁、应该通过重构从根上解决，哪些废话注释可以直接删掉。能转成自动检查规则禁止以后再出现的，直接一并给出来。
```

---

### 22. 写文档去 AI 味 + 允许 AI 唱反调的防讨好条款（Anti-Slop）

- **直连 `pstack` 技能**：[`unslop`](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop)（`/unslop`）· [`technical-writing`](https://github.com/cursor/plugins/tree/main/pstack/skills/technical-writing)
- **本仓关联条目**：[Prompt #54（Anti-Slop 品味与设计决策日志）](54-anti-slop-taste-decision-log.md)

```
重写这段文字，彻底去掉 AI 味：删掉破折号、不要用“不仅是……更是……”这类排比套话、删掉客套开场和客服式结尾、把空洞抽象的大词全部换成具体的动作和数字。最后逐句检查，凡是能原封不动贴进另一个项目文档里的废话，一律删掉。另外请记住：拒绝和反对完全可以接受，如果你觉得某个方案或需求站不住脚，直接指出问题，不要为了顺着我而硬夸。
```

不管写技术文档、产品方案还是日常文章都能直接贴——只要卡死“能原封不动贴进别的项目的废话一律删掉”，文字瞬间干净一大截。

---

## 说明与安装原版 `pstack`

- 模型每隔几个月就会更新换代，工具界面也会不断演变，但和跑得比你快得多的 AI 助手共事，底层章法是不变的：**打破客气喊大目标（`#64`）→ 动手前先对齐（`#65`–`#66`）→ 跑原型代替空谈方案（`#67`）→ 拿实测铁证交卷（`#68`）→ 按倒金字塔把旧错焊死进硬规矩（`#69`）。**
- 如果使用 Cursor 或 Claude Code，可以直接安装 Lauren Tan 维护的原版开源技能包：[`github.com/cursor/plugins/tree/main/pstack`](https://github.com/cursor/plugins/tree/main/pstack)。日常只需记住两个入口：严谨干活时调用 [`poteto-mode`](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode)，不确定选哪个技能时直接问 `/poteto-help`。
- **系列导航**：[#64 宏大目标四连](64-poteto-ambitious-targets-quartet.md) · [#65 动手前对齐与元提示词](65-poteto-pre-execution-alignment-and-meta-prompts.md) · [#66 非编码日常自动化](66-poteto-non-coding-four-step-automation.md) · [#67 以码代计划](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [#68 5 级铁证天梯](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · **#69 倒金字塔护栏与去 AI 味** *（本篇）*。

## 出处

- 方法论与技能作者：**Lauren Tan (`@poteto`)** — 官方开源 `pstack` 仓库：[github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)。
- 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日）；完整保留中文原版 Prompt 文本。
- 局限性：激进删注释（`#21`）适合在命名清晰、测试覆盖良好的仓库推进；确属外部隐性约束且无法用类型或测试表达的简短“Why”注释应酌情保留。
