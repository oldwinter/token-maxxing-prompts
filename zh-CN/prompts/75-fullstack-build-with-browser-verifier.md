> 🌐 [English Original](../../prompts/75-fullstack-build-with-browser-verifier.md) · [返回中文主页](../../README.zh-CN.md)

# 75. 并行构建端到端功能并配实时浏览器 Verifier 验收

把一条面向用户的端到端业务流程拆给后端、前端 UI 与文案/埋点三名并行 worker，最后由未参与编码的独立浏览器 verifier 在真实运行的应用上逐项点击验收后再提 PR。

**直接复制粘贴：**

```
在独立 branch 上使用并行 workers 搭配一名实时浏览器 verifier 构建这条端到端用户流程：
[描述用户流程、路由与预期结果]

1. 先在 PLAN.md 中写一份简短契约（contract）：路由、API 请求/响应结构、状态流转，以及在桌面端（1280px）和移动端（390px）宽度下需要验证的完整用户路径。
2. 派出职责互不重叠的并行 workers：
   - Worker 1（backend/API）：严格按契约实现接口端点、入参校验与单元测试。
   - Worker 2（frontend/UI）：实现页面、各类状态（loading、empty、error）与组件测试。
   - Worker 3（文案与埋点）：编写清晰直白的 UI 文案、错误提示以及 analytics/event 埋点钩子。
3. 将各切片集成到功能 branch 并在本地启动应用。
4. 启动一名未参与写代码的独立 browser-verifier worker：在桌面端和移动端逐条点击走完 PLAN.md 中的每条用户路径，检查浏览器 console 与 network 面板中的报错，并对关键状态截图留证。
5. 修复 verifier 举证的每一处 console 报错、断链流程或布局重叠，重跑浏览器检查后停止。不要 merge，也不要 push。

最后汇报：已建路由、测试输出、verifier 截图与发现项，以及需要我拍板的未决事项。
```

**说明**

- [Prompt 16](16-customer-journey-testing.md) 侧重于审计已有网站；这一条将全栈并行生成与开 PR 前的实时浏览器验收闸门绑在一起。
- 如果你的 agent 环境没有内置浏览器工具，可在第 4 步改用 Playwright 或 Cypress E2E 脚本替代。

**出处**

- 改编自 Antigravity `/swarm` 全栈并行 + 浏览器验收工作流：由独立 workers 分别负责 API、UI 与文案，再由浏览器 agent 在真实运行的流程里压力测试未捕获异常。
- 同步自上游 [ravsau/token-maxxing-prompts](https://github.com/ravsau/token-maxxing-prompts)（上游原编号为 Prompt `#42`，提交 [`4a78245`](https://github.com/ravsau/token-maxxing-prompts/commit/4a7824598b757b3c1c1a0047637cc9ea8b3252c6)）；为保留本仓已发布的 `#37`–`#69` 编号与路径而顺延重编号为 `#75`。
- 局限性：需要可本地启动的开发服务器和浏览器自动化工具（或 Playwright）。本条 prompt 的具体措辞尚未在本 repo 中实测。
