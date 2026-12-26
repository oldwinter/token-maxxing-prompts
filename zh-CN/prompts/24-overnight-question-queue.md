> 🌐 [English Original](../../prompts/24-overnight-question-queue.md) · [返回中文主页](../../README.zh-CN.md)

# 24. 夜间问题研究队列

把平时没空深挖的问题攒进队列，在你睡觉时让 agent 逐一查透，而且第二天早上你还能直接恢复对话继续追问和反驳。

**直接复制粘贴：**

```
为我搭建一套夜间研究问题队列。

1. 构建队列：读取我近期的 agent 会话和笔记，列出我问过但一直没拿到完整答案的问题，并合并我手动写入 QUEUE.md 的条目。只保留最有价值的 10 个，每个一行，写明为什么值得深挖。
2. 编写一个运行器（runner）：在夜间额度重置后，将每个问题作为独立的无头会话（headless session，Claude Code 下使用 `claude -p`）运行，保存一份 markdown 调研报告以及对应的 session ID，方便我随时恢复那场原对话。
3. 守护我的清晨额度：如果当前 5 小时窗口已用超过 20% 则不启动；运行中达到 60% 立即停止；如果本周累计用量超过 80% 则直接跳过当晚。每跑完一个任务后重新检查额度。
4. 涉及代码的调研问题只能运行在 `overnight/*` branch 的临时 git worktree 中，绝不触碰我的主工作区。
5. 清晨汇总成一份总览页（digest）：记录跑了哪些问题、各自耗时、每条对应的恢复对话命令，并内联附上所有报告全文。
```

**出处**

- Rohan Prichard，[I was maxing my Claude 5-hour limit daily and still wasting weekly quota](https://dev.to/rohanprichard/i-was-maxing-my-claude-5-hour-limit-daily-and-still-wasting-weekly-quota-every-night-so-i-built-a-5bmi)：[claude-overnight](https://github.com/rohanprichard/claude-overnight) 正是按照上述额度阈值在夜间自动消化 `/queue`。
- 局限性：它依赖一个未公开的内部接口读取用量，且该接口的响应结构此前已经变更过一次。
