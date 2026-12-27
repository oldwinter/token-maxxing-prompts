> 🌐 [English Original](../../prompts/28-be-delusional.md) · [返回中文主页](../../README.zh-CN.md)

# 28. 敢于“异想天开”

> 灵感来源：[X 上的 @poteto](https://x.com/poteto/status/2126754224843473374)（40,402 收藏）与 [X 上的 @mattshumer_](https://x.com/mattshumer_/status/2132208873868292126)（5,147 收藏）。数据采集于 2026 年 12 月 23 日。

提出一个听起来近乎不可能的目标，再配上一条硬护栏和验证方法。小打小闹的需求只会换来小修小补；足够夸张的目标才会逼着 agent 彻底重构最慢的核心环节。

**直接复制粘贴：**

```
让 <我的应用 / 这个页面 / 这个 build> 提速 100 倍。

动手之前，先连续测量 3 次并保存基线数据。然后找出耗时最长的瓶颈，从根本上重新思考它的工作方式，而不是在旧实现周围小修小补。

规则：
- 现有能正常工作的全部功能必须保持完好。每次改动后都运行 <测试命令>。
- 严禁通过修改测试或 benchmark 来刷出更好看的数字。
- 在独立 branch 上工作，每保留一项有效改动提交一个独立 commit。

当你穷尽思路或撞上物理/硬性上限时停止。向我展示优化前后的实测对比；如果没有达到 100 倍，告诉我究竟是什么卡住了上限。
```

**也可以把第一行替换成：**

- 在保持行为完全不变的前提下，把这个 repo 的代码量砍掉一半。
- 把我们所有已关闭 issues 里的每一个 bug，都转化成一条当年本可以拦住它的测试。
- 把新用户达成 <某个核心目标> 所需的步骤数砍掉一半。

**说明**

- 大多数时候你确实达不到那个夸张的倍数，但真正值钱的是 agent 因此敢于尝试的变革幅度。
- 如果 agent 过早收手，给它发这句：“这些都是不错的收益，但还不是那个真正的大突破，继续深挖。”（源自 [Theo](https://x.com/theo/status/2136193758953976207)，他将这个思路归功于 [@tobi](https://x.com/tobi)）。不过务必保留停止规则，因为大突破有时确实不存在。
- 如果你需要为每次性能优化保留完整实验账本，请配合使用 [Prompt 9](09-benchmark-optimization-loop.md)。
- 想看 Lauren Tan（`@poteto`）完整 22 条实战提示词及其官方开源 [`pstack`](https://github.com/cursor/plugins/tree/main/pstack) 技能映射，可直接继续阅读 [Prompt 64（宏大目标四连）](64-poteto-ambitious-targets-quartet.md) 至 [Prompt 69](69-poteto-inverted-guardrail-pyramid-and-anti-slop.md)。

**出处**

- [X 上的 @poteto](https://x.com/poteto/status/2126754224843473374)（2026 年 11 月 28 日）。**40,402 收藏。** 原帖指出，好的 prompt 就该带着“一点点异想天开（a little delusional）”。
- [X 上的 Matt Shumer](https://x.com/mattshumer_/status/2132208873868292126)（2026 年 12 月 13 日）。**5,147 收藏。** 将同一思路用于游戏开发，让多个 agents 在循环中一边构建一边评判。
- 上述护栏规则为本 repo 补充。收藏数采集于 2026 年 12 月 23 日。
- 局限性：本版措辞尚未在本 repo 中实测验证，欢迎提交 PR 分享你的实测结果。
