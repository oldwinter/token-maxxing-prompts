> 🌐 [English Edition](../../prompts/66-poteto-non-coding-four-step-automation.md) · [返回中文主页](../../README.zh-CN.md)

# 66. 土豆姐（`@poteto`）非编码日常自动化 4 步连招 + 社媒好案例落地彩蛋

> 原作者：**Lauren Tan (`@poteto`)** — 官方开源技能包：[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)  
> 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日 · 《扒完土豆姐一年 210 条帖和 8 篇长文，我整理出 22 条拿来就能用的 AI 提示词》，第 3/6 部分：Prompt `#10–#13` + 彩蛋 A）。

`@poteto` 全网收藏最高的一篇长文（超过 3.4 万收藏）压根没讲写代码，而是教普通人把日常工作和生活里的重复活系统化地甩给 AI。核心洞见只有一句：**大多数人做不好自动化，是因为把流程当成了目标。**

比如每天看邮件、填预约表、给客户发确认信——填表和发邮件都不是目标，真正目标是让客户顺畅完成预约、别漏单、少出错。如果一上来就死板地教 AI “第一步点哪、第二步复制哪”，它只会机械复刻你过去手工绕远路的笨办法。

正确顺序是下面这套 4 步连招：**先交接目标 → 再倒出旧流程并锁死执行 → 一次一问榨出隐性经验并模拟彩排 → 最后让 AI 反过来挑战升级旧流程、把重复手工搬运写成确定性脚本。**

- **关联 `pstack` 技能**：[`automate-me`](https://github.com/cursor/plugins/tree/main/pstack/skills/automate-me)（`/automate-me`）· [`principle-build-the-lever`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-build-the-lever) · [`poteto-mode`](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode)

---

## 直接复制粘贴（按顺序执行 `#10–#13`）

### 10. 第一步：目标说不清，先让 AI 反向采访你

```
我想把一件长期重复的事交给你全权负责，但我现在还说不太清最终目标该怎么定义。请你像助理一样通过提问来采访我，帮我把想要的结果彻底聊清楚，直到我们定出一个我都满意的目标。
```

---

### 11. 第二步：语音/文字交接旧做法，但锁死先别开干

```
平时我自己为了达成这个目标，一般是这样做的：
【这里直接用语音或文字倒出你的步骤、常用软件、信息来源和验收方法】

我希望你思考怎么把整件事彻底接过去。在你正式开始干活之前，先用最简单的大白话重述一遍你理解的目标和全流程，让我核对修改。现在先不要执行，我们先把流程对齐。
```

---

### 12. 第三步：一次只问一个问题，榨出你的隐性经验并模拟演练

```
帮我找找我刚才漏讲了哪些关键细节。请围绕这四个方面向我提问：我平时靠什么做判断、信息具体从哪里拿、怎么检查活干对了没有、遇到什么情况必须停下来找我确认。记住每次只问一个问题，全部问完后，再拿几个真实场景和我模拟走一遍，让我给你反馈，确认没问题我们再正式自动化。
```

人干熟一件事后，脑子里藏着大量下意识的判断（比如客户在邮件和系统里留的预约时间冲突了，平时信哪个？什么时候必须多留半小时缓冲？）。强制 AI 一次只问一个问题，最容易把这些平时说不出口的隐性经验掏干净。

---

### 13. 第四步：让 AI 反过来挑战并升级你的旧流程

```
对照我最初想要的结果，重新审视一遍我们刚才对齐的流程。如果你发现有更直接、更省事的做法，直接提出来改进。顺便告诉我，里面有哪些反复手工搬运的步骤，可以干脆写成固定的小脚本或工作流，以后更稳也更省算力。
```

---

## 彩蛋 A：把社媒刷到的好经验直接套到自己身上

在社交平台上刷到别人的好经验、好案例，不知道怎么落地到自己日常工作时，直接把整段内容贴给熟悉你背景的 AI，补上这一句：

```
通读上面这段分享，结合你对我工作和日常生活的了解，挑出几个我立刻就能用上的具体改进点子。
```

---

## 说明与系列导航

- 第四步把反复手工搬运抽成固定脚本的思路，直接呼应 [`principle-build-the-lever`](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-build-the-lever) 与本仓 [Prompt #6（将历史记录提炼为可复用 Skill）](06-mine-into-skill.md)。
- **系列导航**：[#64 宏大目标四连](64-poteto-ambitious-targets-quartet.md) · [#65 动手前对齐与元提示词](65-poteto-pre-execution-alignment-and-meta-prompts.md) · **#66 非编码日常自动化** *（本篇）* · [#67 以码代计划](67-poteto-code-as-plan-prototypes-and-safe-migration.md) · [#68 5 级铁证天梯](68-poteto-five-tier-proof-ladder-and-attack-premise.md) · [#69 倒金字塔护栏与去 AI 味](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)。

## 出处

- 方法论与技能作者：**Lauren Tan (`@poteto`)** — 官方开源 `pstack` 仓库：[github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)。
- 整理出处：[X 上的 `@double_burger_2`](https://x.com/double_burger_2/status/2127323678656618631)（2026 年 11 月 30 日）；完整保留中文原版 Prompt 文本。
- 局限性：第 3 步与彩蛋 A 在保留个人长期记忆或真实日常上下文的会话中效果最佳。
