> 🌐 [English Original](../../prompts/11-implicit-state-machines.md) · [返回中文主页](../../README.zh-CN.md)

# 11. 找出隐式 State Machine

> 灵感来源：[X 上的 @steveruizok](https://x.com/steveruizok/status/2116552016218710389)（16,014 收藏）与 [X 上的 @Voxyz_ai](https://x.com/Voxyz_ai/status/2119444845890617507)（22,612 收藏）。数据采集于 2026 年 12 月 23 日。

这是一次全 repo 深度通读。Agent 会追踪每一处状态变化（布尔标记、时间戳、可空字段、`if` 判断），还原出你应用内部真实存在的生命周期。它需要大 context window 和海量阅读，正好用来消化富余额度。

**直接复制粘贴（简短版）：**

```
找出我应用里所有的隐式 state machines
```

**直接复制粘贴（可直接用于行动的审计报告版）：**

```
审计这个代码库中的所有隐式 state machines。

找出那些通过布尔值、枚举、时间戳、状态字段、条件判断或异步事件间接编码状态及状态流转的业务流程。

针对每条业务流程：
1. 列出所有状态以及合法的状态流转路径。
2. 指出对应的文件路径和行号。
3. 列出当前代码实际允许出现的非法或自相矛盾的状态组合。
4. 排查 race conditions、缺失的状态流转以及不一致的状态处理逻辑。
5. 按真实的线上 bug 风险对发现项排序。
6. 给出建议：究竟是值得引入显式 state machine，还是用简单条件判断就足够。

不要修改任何代码。把具体可复现的问题排在纯理论风险之前。
```

**说明**
- 所谓隐式 state machine，就是一段没人明文写下来的生命周期：既没有统一的状态枚举，也没有合法流转表。状态散落在多个文件的各种 flag 和时间戳里，导致系统能走入没人预想过的荒谬组合——比如已经取消订阅的用户依然拥有访问权限。
- 先跑简短版摸底；当你需要精确的文件行号和按风险排序的清单时，再跑完整版。
- 审计阶段保持只读。随后在独立 branch 上修复排名前几的问题：收口为一个枚举、一个 `canTransition(from, to)` 校验函数，并为每条流转配一条测试。
- 想防止以后继续滋生隐式 state machine，可以在 `CLAUDE.md` 或 `AGENTS.md` 中加入一条“禁止隐式 state machine”的规则。规则原文见[完整页面](https://github.com/ravsau/god-tier-prompts/blob/main/prompts/01-implicit-state-machines.md#keep-new-ones-out)。

**实战报告**
- Lars Trieloff（Adobe）在 helix-opspile 上运行了这条 prompt。结果显示只有一张表有真正的 status 字段，其余状态全藏在可空时间戳、租约（leases）和内存 flag 里。它揪出的第一个已知缺陷是：重试（Retry）时同一条回复可能会被发送两次。
  [原帖](https://x.com/trieloff/status/2116867892797165660) ·
  [Issue](https://github.com/adobe/helix-opspile/issues/233)
- Daniel Lockyer 晒出了他的 agent 总结：“我一共找出了大约 70 个隐式 state machines。”
- 更多实测凭证及后续 refactor 案例（Foundry、Alloy、Hyperlane）：
  [god-tier-prompts](https://github.com/ravsau/god-tier-prompts/blob/main/prompts/01-implicit-state-machines.md#who-vouched-for-it)

**出处**
- Steve Ruiz 于 2026 年 10 月 31 日在 X 上发布了简短版 prompt，配文仅两个词：“good prompt”。
  [原帖](https://x.com/steveruizok/status/2116552016218710389)。**16,014 收藏。**
- [X 上的 Vox](https://x.com/Voxyz_ai/status/2119444845890617507) 于 2026 年 11 月 8 日补充了面向用户、开发者和 agents 的落地目标。**22,612 收藏。** 两项数据均采集于 2026 年 12 月 23 日。
- 局限性：现有证据均为开发者在自家代码上实测的帖子和 PR，尚未与普通的“找 bug”prompt 做过对照实验，且发现数量高度取决于具体 repo。
