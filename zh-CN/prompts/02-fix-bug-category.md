> 🌐 [English Original](../../prompts/02-fix-bug-category.md) · [返回中文主页](../../README.zh-CN.md)

# 2. 修复单一明确范围的 Bug 类型

别只说“去修 bug”。明确指定一种 bug 类别，给出清晰的完成标准（definition of done）和一条能够证明修好了的验证命令。边界清晰，才能放心让它无人值守运行。

**直接复制粘贴：**

```
在这个 repo 中修复某一明确边界内的 bug 类型：<例如：所有未处理的 promise rejections / 所有 API 响应缺失的空值检查 / 所有不正确的 HTTP 错误状态码>。

规则：
  - 只处理这一类问题，不要 refactor 无关代码。
  - 完成标准（definition of done）：该类别下的每一处实例要么全部修复，要么明确列出“保留未改，原因：<理由>”。
  - 修改完成后，运行 <验证命令，例如 `npm test`、`pytest -q`、linter> 并粘贴完整输出。若未通过，继续修复直到通过。
  - 输出一份总结：逐文件列出改动内容，以及你有意跳过的条目。

将全部改动整理为单个聚焦的 commit/PR，方便我一次性完成 review。
```

**说明**
- 验证命令才是整件事的核心——没有跑通的命令输出，就不算“完成”。
- 非常适合的类别：单条 lint 规则、某一种异常类型、某一处已废弃的 API 调用。

**出处**
- Anthropic：“给 Claude 提供验证自身工作的方法。”
  [最佳实践](https://code.claude.com/docs/en/best-practices)
- OpenAI：在 prompt 中写明 “Done when:”。
  [Codex 最佳实践](https://learn.chatgpt.com/guides/best-practices)
- Google：将大型变更拆分为独立小分片，每个分片单独测试。
  [Software Engineering at Google, ch. 22](https://abseil.io/resources/swe-book/html/ch22.html)
