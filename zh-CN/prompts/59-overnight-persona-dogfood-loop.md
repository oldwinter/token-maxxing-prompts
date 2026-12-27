> 🌐 [English Original](../../prompts/59-overnight-persona-dogfood-loop.md) · [返回中文主页](../../README.zh-CN.md)

# 59. 过夜 Persona 驱动的 `/dogfood` 自治打磨循环

> 出处：[X 上的 Kieran Klaassen (@kieranklaassen，Every / Compound Engineering)](https://x.com/kieranklaassen/status/2059378058822635918)（2026 年 5 月 26 日 · 1.74 万浏览 · 141 收藏，本仓额外收录）。

在睡前给 Codex 或 Claude Code 下达一个持续过夜的 `/dogfood` 目标：加载你的真实用户 Persona、产品战略文档并启动真实应用，像真人一样从各个角度反复“踢轮胎”挑毛病、逐项修复、端到端实测验证，并把每一轮学到的教训沉淀回测试与文档（Compound Engineering：`Plan → Work → Review → Compound`）。

**作者原话摘录**

> *"You can set a goal in Codex or Claude Code overnight and say to dogfood your feature, your idea, your app everything, or a specific part. It will just keep going and figuring out what can be improved. Like, it were a real person. It loads from your personas, from your strategy docs, from everything, and tries to kick the tires from every angle."*
>
> （你可以在睡前给 Codex 或 Claude Code 设定一个目标，让它去 dogfood 你的功能、点子、整个应用或某个特定模块。它会像一个真人一样持续探索还能改进什么——加载你的用户 Persona、战略文档和所有背景信息，从每一个角度反复试探打磨。）

**直接复制粘贴（Compound Engineering 过夜 `/dogfood` Prompt）：**

```
请在独立 Git 分支 / Worktree 中，按照 Compound Engineering 循环（`Plan → Work → Review → Compound`），对 <目标功能 / 指定流程 / 整个应用> 运行一场过夜的、由 Persona 驱动的 `/dogfood` 自治打磨任务。

1. 先加载真实上下文并跑起应用
   - 阅读我们的产品战略文档、设计规范、用户 Persona（如 `docs/PRODUCT.md`、`docs/DESIGN.md`、Persona 文档与近期用户反馈/Issues），并通过浏览器或模拟器工具真正启动运行中的本地应用，像真人一样上手操作。

2. 按不同 Persona 全方位“踢轮胎”
   - 站在每个目标 Persona 的视角，逐一走通核心任务路径：首次引导、主流程、空状态、弱网/断网报错、边界输入、移动端/窄屏布局、键盘导航以及容易误解的文案。
   - 不要只盯着控制台报错：凡是别扭、卡顿、违背产品战略文档或低于真实用户预期的地方，一律记录下来。

3. 按 `Plan → Work → Review → Compound` 整夜持续循环
   - **Plan**：按用户影响度排序体验卡点，每次聚焦挑选一个明确改进点。
   - **Work**：在当前分支上干净地完成修复，每个独立改进单独 commit。
   - **Review**：重新在真实应用里端到端走一遍该 Persona 旅程（附截图/控制台/网络检查与自动化测试），证明体验确实变好且无 Regression。
   - **Compound**：每验证通过一项改进，就同步补齐回归测试、Persona 验收清单或 `docs/` 规范，防止同类体验问题日后复发。

4. 清晨交接报告
   - 整夜持续自治运行，不要中途停下来询问是否继续。遇到破坏性产品转向或不可逆 Schema 变更时先跳过，记入“待产品拍板”清单。
   - 天亮前留下一份清晰的分支/PR 总结：已实测的 Persona 列表、按 commit 排列的已落地改进（附前后验证证据）、新沉淀的测试与规范，以及待人工决定的产品项。
```

**说明**

- **为什么引入 Persona 与战略文档能拉开质变**：不喂 Persona 和战略文档时，Agent 往往只查 JS 报错和死链；喂了“用户是谁、产品主张什么”之后，它才会真正揪出流程死胡同、含糊文案和缺失状态。
- **与 [Prompt 16（客户旅程测试）](16-customer-journey-testing.md) 的区别**：Prompt 16 偏向单轮脚本化走查；本条强调在 Compound Engineering（`Plan → Work → Review → Compound`）框架下整夜连续多轮迭代，并把每一轮洞察复利沉淀到代码库中。
- 可搭配 [Prompt 47（产品体验 8 原则与动效审计）](47-ux-and-motion-audit.md) 与 [Prompt 53（`.claude/skills/verify` 与 `docs/PRODUCT.md`）](53-claude-code-2026-twelve-workflows.md) 一起使用。

**出处**

- [X 上的 Kieran Klaassen (@kieranklaassen)](https://x.com/kieranklaassen/status/2059378058822635918)（2026 年 5 月 26 日 · 1.74 万浏览 · 141 收藏）。
- 保留原帖核心描述，并整理为贴合 Every Compound Engineering 循环的可运行过夜 `/dogfood` Prompt。
- 局限性：前提是具备可运行的本地/测试环境与浏览器或模拟器控制能力，纯静态读源码无法替代真实上手体验。
