> 🌐 [English Original](../../prompts/54-anti-slop-taste-decision-log.md) · [返回中文主页](../../README.zh-CN.md)

# 54. Anti-Slop 品味与设计决策日志

> 出处：[X 上的 Thariq (@trq212，Anthropic Claude Code 团队)](https://x.com/trq212/status/2136923689232855137)（2026 年 12 月 26 日 · 不足 24 小时内 82.8 万浏览 · 16,849 点赞 · 22,858 收藏，本仓额外收录）。

在任何非琐碎的功能实现 Prompt 末尾附上这两句话，即可有效消灭静默滋生的“AI Slop（味精感默认决策）”：与其让 Agent 把几十个未言明的权衡悄悄埋进庞大的 Diff 里，不如让它在实现过程中实时记录所有不在 Prompt 里的品味与设计抉择，并在结束时连同它曾考虑过的备选方案一并输出，供你几秒内快速把关。

**直接复制粘贴：**

```
在实现这个任务的过程中，请持续记录你在 Prompt 未明确规定的地方所遇到的所有品味与设计决策。结束时把这份清单输出给我，并为每一项列出你当时考虑过的其他备选方案。
```

**说明**

- **比事前穷举规格更高效**：你不必在开工前就把所有边界条件、微交互、命名偏好或接口细节全部写死。Agent 执行期间不会反复打断你，交付时又能给你一份一目了然的决策清单。
- **沉淀为长期品味文档**：如果你在这份清单里反复推翻某类默认选择，直接把它沉淀进 `docs/DESIGN.md`、`docs/PRODUCT.md` 或 `CLAUDE.md`（参考 [Prompt 29](29-corrections-into-rules.md) 与 [Prompt 53](53-claude-code-2026-twelve-workflows.md)），后续就不用再重复强调。
- **跨领域通用**：不仅适用于前端 UI/UX 与文案打磨，对 CLI 交互手感、报错文案、Schema 权衡和 API 接口设计同样好使。

**出处**

- [X 上的 Thariq (@trq212)](https://x.com/trq212/status/2136923689232855137)（2026 年 12 月 26 日 · 82.8 万浏览 · 16,849 点赞 · 22,858 收藏）。
- 对应原作者两句话原版 Prompt 完整直译（英文原文见 [English Original](../../prompts/54-anti-slop-taste-decision-log.md)）。
- 局限性：开销极低；但如果是持续数小时的超长会话，建议让 Agent 将这份决策清单追加写入临时 Markdown 文件，避免 Context Window 压缩时丢失前期决策记录。
