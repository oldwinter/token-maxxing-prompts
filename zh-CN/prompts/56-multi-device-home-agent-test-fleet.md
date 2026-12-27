> 🌐 [English Translation](../../prompts/56-multi-device-home-agent-test-fleet.md) · [返回中文主页](../../README.zh-CN.md)

# 56. 家庭多设备 AI Agent 自动化测试集群与 Lockfile 无人值守 CI/QA

> 出处：[X 上的 Tw93 (@HiTw93)](https://x.com/HiTw93/status/2122266871827398881)（2026 年 11 月 16 日 · 6.1 万浏览 · 779 点赞 · 702 收藏，中文原创，本仓额外收录）。

为多平台软件与自主编码 Agent 搭建一套 7×24 小时运行的家庭多设备测试集群：把主力开发 Mac 与常驻测试机彻底物理隔离，把所有会抢鼠标/焦点的 GUI E2E 测试搬离主力机，用轻量无障碍树 CLI 替代纯截图轮询，用自托管 Runner + Ubuntu 预检替代高价云端 macOS CI，并用原子 `noclobber` 锁文件杜绝 CI 与多 Agent 撞车。

**核心架构要点（提炼自 Tw93 实战方案）**

- **主力机与测试机物理分离**：主力 Mac 只做编码与总控；闲置旧设备组成 24/7 测试集群各司其职：
  - 旧 Mac（如 M2 Pro）：常驻运行 macOS GUI E2E 测试与自托管 CI Runner。
  - USB 直连旧 iPhone（如 iPhone SE3 + WebDriverAgent）：负责真实 iOS 触控与界面回归。
  - Parallels Win11 ARM 虚拟机：用于日常高频跨平台快测。
  - 真实 x64 Windows 笔记本（如 ThinkPad）：专抓虚拟机复现不了的真机问题——SmartScreen 拦截、Windows Defender 误报、非整数倍 DPI 缩放与电池/休眠行为。
  - Linux VM / Debian NAS：覆盖 GNU 与 BSD 工具链差异以及 `.deb` / `.rpm` 打包安装验证。
- **GUI 状态结构化文本优先**：用轻量无障碍树查询（`ax tree <pid>`）加原生 `CGEvent` 输入模拟，把桌面界面转成低 Token、确定性的结构化文本上下文；只有在卡死或无障碍树信息缺失时才退回截图视觉排查。
- **自托管 Runner + 轻量预检降本**：用自家常驻 Mac 替代昂贵的云端 macOS CI Runner，并在前面挂一个极快的 Ubuntu 预检 Job，直接跳过已经测过或无需触发 GUI 测试的 commit。
- **原子 `noclobber` 锁文件防多 Agent 撞屏**：利用 shell 原子 `noclobber` 忙碌锁文件（写入项目标识、占用者、时间戳、重试退避与超时清理），配合 Agent 间排班协商，确保多个并发 Agent 与 CI 绝不会在同一块屏幕上互抢焦点。

**直接复制粘贴（架构设计与脚本脚手架 Prompt）：**

```
帮我为我的项目设计和搭建一套“家庭多设备 AI Agent 自动化测试集群 + 无人值守自托管 CI/QA 基础设施”，让编码 Agent 能够端到端验证 macOS、iOS、Windows 与 Linux 构建，同时绝不在我日常使用的主力开发机上抢鼠标和窗口焦点。

请输出架构方案并编写可直接落地的自动化脚本，完整覆盖以下 5 个核心模块：

1. 设备拓扑与职责隔离
   - 将我的主力 Mac 严格限定为开发与编排机；把所有涉及鼠标、键盘焦点与 GUI E2E 的测试全部迁移到 24/7 常驻测试设备（例如：旧 Mac M2 Pro、通过 WebDriverAgent 连接的真机 iPhone SE3、Parallels Win11 ARM VM、用于验证 SmartScreen / Defender / DPI / 电池行为的真机 x64 Windows ThinkPad，以及用于排查 GNU vs BSD 差异和 `.deb`/`.rpm` 打包的 Linux VM / Debian NAS）。
   - 为所有节点生成清晰的 SSH / Tailscale 清单配置与健康检查脚本。

2. 结构化文本优先的原生 GUI 操控 CLI
   - 设计或封装一套轻量 CLI，通过无障碍树（如 `ax tree <pid>`）将目标应用的界面状态转成紧凑的结构化文本上下文，并通过原生 `CGEvent`（macOS）/ UI Automation（Windows）注入输入，避免盲目按坐标点击。
   - 明确升级策略：默认优先读无障碍树以节省 Token 与提升确定性，只有在节点缺失或界面卡死时才降级调用截图视觉诊断。

3. 省钱的自托管 CI 与 Ubuntu 前置预检
   - 在常驻测试节点上配置自托管 CI Runner（如 GitHub Actions Self-Hosted Runner），替代昂贵的云端 macOS Runner。
   - 在流水线最前面加一个极快的 Ubuntu 预检 Job，自动识别纯文档改动或已测试过的 commit 并跳过冗余的 macOS / GUI 任务。

4. 原子 `noclobber` 屏幕锁文件与多 Agent 排班协商
   - 基于原子 `noclobber` 忙碌锁文件实现一套命令行锁管理器，防止 CI 任务与多个并发 Agent 在同一块屏幕上撞车。
   - 每个锁文件必须记录项目标签、持有者 ID、时间戳与超时阈值；支持带退避的重试、过期死锁自动清理，以及轻量的队列/状态查询命令，让 Agent 之间可以协商排队而非直接报错退出。

5. 端到端冒烟验证手册
   - 为每个平台提供一条无人值守冒烟命令，一次性验证 SSH 连通性、锁获取/释放、GUI 无障碍树抓取与日志产物回收全链路可用。

请先检查我当前的 CI 配置和目标平台，给出完整目录结构与脚本草案，等我确认后再改动任何机器配置。
```

**说明**

- **为什么必须保留一台真机 x64 Windows**：ARM 虚拟机跑快测很方便，但桌面端真正会坑用户的 SmartScreen 拦截、Defender 误杀、125%/150% DPI 模糊错位以及合盖休眠唤醒异常，往往只有在物理 x64 机器上才能稳定暴露。
- **为什么无障碍树优于纯截图循环**：用 `ax tree <pid>` 读文本树比每次传全屏高分截图省下大量 Token、响应更快且不受坐标偏移影响，截图只需作为兜底手段。
- 可搭配 [Prompt 33（让你的 CI 更快、更省钱）](33-faster-ci.md) 与 [Prompt 53（Claude Code 12 条工作流中的 `.claude/skills/verify`）](53-claude-code-2026-twelve-workflows.md) 使用。

**出处**

- [X 上的 Tw93 (@HiTw93)](https://x.com/HiTw93/status/2122266871827398881)（2026 年 11 月 16 日 · 6.1 万浏览 · 779 点赞 · 702 收藏）。
- 基于原作者分享的家庭多设备 AI 测试集群实践整理为可直接复用的架构与搭建 Prompt。
- 局限性：具体节点拓扑与权限取决于你的局域网与系统版本；自托管 Runner 切勿在未做隔离的情况下直接对不受信任的公开 Fork PR 开放执行。
