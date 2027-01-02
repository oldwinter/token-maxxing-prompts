> 🌐 [English Original](../../prompts/23-api-price-receipt.md) · [返回中文主页](../../README.zh-CN.md)

# 23. 按 API 费率核算你的月度用量

算一算你手里的包月订阅，如果放到按量计费的 API 上到底值多少钱——以及这些钱究竟换回了什么实际产出。

**直接复制粘贴：**

```
根据我本机的会话日志（Claude Code 位于 ~/.claude/projects/**/*.jsonl），按服务商公开的 API 单价核算我过去 30 天的 agent 用量。

1. 按模型统计 input、output、cache-write 和 cache-read tokens，并按 message ID 和 request ID 去重。从服务商官方定价页读取当前的每百万 token 单价并注明出处。
2. 按天、按模型、按项目目录以及按 token 类型汇报等效 API 费用。展示 cache reads 和 subagents 各自占了多大比例。
3. 在每个项目旁边，根据 git 记录列出同一时期实际交付的成果：已合并 PRs、commits、发布的文件。标出那些消耗巨大却毫无产出的项目。
4. 最后用一张总表收尾：订阅套餐价格、等效 API 费用、杠杆倍数（ratio），以及“单位交付成果成本”最好和最差的各 3 个项目。

保存统计脚本和最终报表，并注明统计日期范围与价格来源。
```

**出处**

- AI, Actually 发表于 Level Up Coding：[My $200 Claude Max plan ran $8,400 of API-priced work in 23 days](https://levelup.gitconnected.com/my-200-claude-max-plan-ran-8-400-of-api-priced-work-in-23-days-76d9cd88697e)：23 天内跨越 940 个会话共 48,169 次调用，折合 API 费用约 8,424 美元，其中 70% 来自 cache reads。
- 局限性：仅来自单人单机一个月的实测数据；将用量与 git 实际交付成果关联对比的部分由本 repo 补充。
