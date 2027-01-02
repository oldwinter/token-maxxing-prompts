> 🌐 [English Original](../../prompts/76-e2e-verification-and-bugbash.md) · [返回中文主页](../../README.zh-CN.md)

# 76. 用 e2e 将应用 Repo 升级为自验证项目与自治 Bug Bash

> 出处：[e2e-inc/e2e](https://github.com/e2e-inc/e2e)（`e2e@0.26.1+` · 官方 [`e2e`](https://github.com/e2e-inc/e2e/blob/main/skills/e2e/SKILL.md) 与 [`create-verification-skill`](https://github.com/e2e-inc/e2e/blob/main/skills/create-verification-skill/SKILL.md) Skills 及随包文档 · 本仓原创整理）。

把额度重置前剩下的 tokens 投入到真正复利的工程资产上：用 [`e2e-inc/e2e`](https://github.com/e2e-inc/e2e) 将任意 Web、Electron、Desktop 或 Mobile 代码库改造成**自验证项目**——默认落地“零模型确定性 CI 闸门（`--strict-cache`）+ 本地 `@e2e-dev/acp` 探索与自愈”双模式架构，按官方范式生成项目级 `.agents/skills/verify-<app>/` 验证 Skill，执行自治 `e2e explore` Bug Bash 并将每个实锤缺陷沉淀为带 `bugbash` 标签的确定性复现用例，最后附上定期升级与防漂移维护钩子。

**默认推荐的双模式架构**

| 模式 | 运行环境 | 驱动方式 | 模型 / API Key 依赖 |
|---|---|---|---|
| **零模型确定性 CI 闸门** | CI 与 PR 合并门禁（`CI=1 npx --no-install e2e run --strict-cache`） | 精确 Locators + `expect()` 断言，配合提交到仓库的 `.e2e/cache/*.replay.yaml` 回放 `agent.act` 步骤 | **零调用、零密钥**——`agent.act` 要么完整回放，要么快速失败（`REPLAY_STALE` / `REPLAY_MISSING`，退出码 2，不重试） |
| **本地 Agentic 自愈与探索** | 本地开发机（`npx --no-install e2e run` / `e2e explore` / `e2e mcp`） | 通过 `@e2e-dev/acp`（`antigravity()`、`codex()`、`claudeCode()`、`devin()`）或用户选定的订阅/本地/API provider 驱动 | **复用本地登录态或指定 provider**——本地以 `read-write` 缓存模式自动自愈失效的 `agent.act` 并驱动 `e2e explore` Bug Bash |

---

## 直接复制粘贴

### 1. 主 Prompt——将当前 Repo 升级为自验证 `e2e` 项目并执行自治 Bug Bash

```
请在独立的 Git branch / worktree 中，使用 `e2e-inc/e2e`（`e2e@0.26.1+`）把当前仓库改造成一个可自验证的项目。全程以真实运行结果为证据，严格按以下阶段与护栏推进。

全程使用当前仓库对应的包管理器命令（安装 `e2e` 后使用 `npx --no-install e2e`、`pnpm exec e2e`、`yarn exec -- e2e` 或 `bunx --no-install e2e`）。绝不凭记忆猜测 `e2e` 的 API、配置字段或 CLI 参数——安装完成后，务必对照随包附带的版本匹配文档 `node_modules/e2e/docs/` 与 `node_modules/e2e/skills/e2e/SKILL.md` 核实。

### 阶段 1：先检视、先立护栏（未确认前不改配置）

1. **识别可驱动的 UI / API 界面：** 检查代码库，识别主要交互面及对应的 `e2e` 引擎：
   - Web UI 或 HTTP API → `@e2e-dev/web`
   - Electron 应用 → `@e2e-dev/electron`（experimental）
   - 原生 macOS 13+ / Windows 10+ x64 桌面应用 → `@e2e-dev/desktop`（experimental）
   - iOS / Android 应用 → `@e2e-dev/mobile`
   - **硬性止损：** 如果当前仓库没有可驱动的 UI/应用交互面（例如纯 CLI、基础库或批处理脚本），立即停止、不要写入任何文件，并说明原因。
2. **并行保留现有测试框架：** 检查 `package.json`、CI 工作流与现有测试套件（Playwright、Cypress、Vitest、Jest 等）。让原有 runner 继续保持安装且全绿，与 `e2e` 并存——绝不删除或破坏既有测试。尽可能复用现成的 Locators、种子数据脚本与登录辅助逻辑（若后续分片迁移，再查阅 `node_modules/e2e/docs/migrate/<runner>.mdx` 或 `@e2e-dev/core`）。
3. **版本锁定规则：**
   - 对实验性引擎（`@e2e-dev/electron`、`@e2e-dev/desktop`）在 `package.json` 中**锁死精确版本号（禁止使用 `^`）**，并记录锁定版本与升级前核查 release notes 的要求。
   - 首次安装 `@e2e-dev/web` 或 `@e2e-dev/mobile` 时省略版本号，让包管理器解析兼容版本（引擎包与 `e2e` 独立发版；若显式安装 `@e2e-dev/core`，须确保其版本与 `e2e` 完全一致）。
4. **写配置前先确认模型 / Provider 模式：**
   - 优先尊重我已明确指定的模式（包括纯 Locators 模式）；否则沿用现有 `e2e.config.*` 中的 provider 配置。
   - 若尚未配置任何 provider，在运行 `e2e init`、修改 `e2e.config.ts` 或编写 agent 测试之前，**先停下来问我**本地 agent 步骤要接哪种模式：
     - 默认推荐：`@e2e-dev/acp` 复用本地编码 Agent（`Antigravity` / `Codex` 搭配 `@agentclientprotocol/codex-acp` / `Claude Code` 搭配 `@agentclientprotocol/claude-agent-acp` / `Devin`）
     - 订阅登录（`e2e login openai` / `github-copilot` / `opencode-console` / `spacexsi`）
     - 本地模型或 API provider
     - 纯 Locators（不接模型）
   - 绝不索要或硬编码明文密钥。账号密码与 token 一律写在 `e2e.config.ts` 的 `credentials` / `secrets` 中，并严格从 `E2E_SECRET_*` / `E2E_USER_*` 环境变量读取；仅面向本地或预览环境使用合成测试数据（未经明确批准，绝不触碰生产环境、产生扣费或向真实用户发消息）。

### 阶段 2：落地默认双模式架构

1. **安装并配置 `e2e.config.ts`：**
   - 在 `services` 中通过 `server()` 声明开发服务（固定 `port`、`readyPath`，本地安全复用时设置 `reuseExisting: true`；注意 CI 会自动忽略 `reuseExisting`），并将应用传给引擎（`web({ app: { service } })`、`electron({ app: { appPath } })`、`desktop({ app: { appPath | bundleId } })` 或 `mobile({ platform, app: { bundleId } })`）。
   - 安装 `e2e` Skill（`npx skills add e2e-inc/e2e` 或确认已引用 `node_modules/e2e/skills/e2e/SKILL.md`），若缺少 `e2e mcp` 配置则补齐。
   - 运行 `e2e doctor`（Electron / Desktop / Mobile）与 `e2e list`，确认环境与配置零报错。
2. **零模型确定性 CI 闸门（`--strict-cache`）：**
   - 编写不依赖模型的冒烟测试（`tests/smoke.e2e.ts`）与核心用户路径测试，遵循 arrange → act → assert 结构（每条 UI 测试以 `app.open()` 或 `screen.navigate()` 开头，动态输入值用 `unique()` 包裹，用 `test.extend` fixture 的 `try`/`finally` 负责清理，列表编辑/删除操作始终作用于第二条可见项，禁止硬编码 sleep）。
   - 为实现 CI 零 API Key 运行，使用“精确 Locators + `expect()` 断言 + 已录制回放的 `agent.act` 步骤”组合。零密钥 CI 任务中避免使用未缓存的 `agent.assert`（`--strict-cache` 仅强制约束 `agent.act` 回放，未命中缓存的 `agent.assert` 仍会调用 judge 模型）。
   - 配置 `.gitignore`，只提交有效的 `.replay.yaml` 回放录制，忽略临时 `.e2e/` 报告与 Bug Bash 产物：
       .e2e/*
       !.e2e/cache/
       .e2e/cache/*
       !.e2e/cache/*.replay.yaml
   - 提交前逐一检查生成的 `.replay.yaml` diff，确保没有混入敏感信息。
   - 新增或更新 CI 步骤：运行 `CI=1 <runner> e2e run --strict-cache --exclude-tag bugbash`（Linux Electron CI 需外包 `xvfb-run --auto-servernum`），按需设置 `E2E_TELEMETRY_DISABLED=1`，并配置 `if: always()` 上传 `.e2e/` 诊断产物。
3. **本地 Agentic 自愈与探索：**
   - 将 `@e2e-dev/acp`（`antigravity()`、`codex()`、`claudeCode()` 等）或我选定的 provider 接入 `e2e.config.ts` 的 `agents.default`（按需配置带领域术语与已知问题清单的 `agents.explorer`），让本地默认以 `read-write` 缓存模式运行：UI 改版导致旧录制失效时由本地 Agent 接管自愈并更新 `.replay.yaml`，同时开箱支持 `e2e explore`。
   - 本地录制或自愈完 `agent.act` 后，使用 `--no-cache` 单独重跑一次该用例，证实不靠旧缓存也能从头达成目标。

### 阶段 3：生成项目级验证 Skill（`.agents/skills/verify-<app>/`）

参照 `e2e-inc/e2e` 的 `create-verification-skill` 范式，生成 `.agents/skills/verify-<app>/`（`<app>` 取小写包名或仓库名；若仓库存在 `.claude/skills/`，同时创建相对符号链接 `.claude/skills/verify-<app>` -> `../../.agents/skills/verify-<app>`）。所有章节必须填入真实仓库事实，零占位符：

1. **`.agents/skills/verify-<app>/SKILL.md`**（含 YAML frontmatter：`name: verify-<app>` 与写清应用名、交互面和触发时机的 `description`）：
   - **Read first**：指向已安装的 `e2e` Skill、`node_modules/e2e/docs/`、`e2e.config.*` 与测试文件 glob。
   - **Launch**：精确的构建/启动/就绪检查路径（`server()` 服务或手动 dev 命令）、端口、环境变量、种子账号及多实例隔离规则。
   - **Doctor**：只读健康检查（`<runner> e2e list` + 无模型 `tests/smoke.e2e.ts`；需登录的应用同时验证已保存的 auth session 恢复）。
   - **Drive**：说明何时用实时 `e2e mcp` 会话（`open_session`、`observe`、`run_code`、`locate`、`open_session {test}`）以及何时写 `tests/` 下的脚本测试，列出 credentials、sessions 与稳定 Locators 约定。
   - **Evidence**：说明 `.e2e/report.json`、`.e2e/results/<test>/trace.md`（`--trace on`、`--video`）、命名截图、`--output .e2e/proof/<name>`（防止后续运行覆盖留证）以及外部副作用存储核查（数据库行、文件、日志）。
   - **Explore / Bug Bash**：说明如何依据 `features/` 中的 charters 执行 `<runner> e2e explore`、本地环境限制、personas、`.e2e/bugbash/` 输出目录，以及用带 `bugbash` 标签的失败复现用例实锤缺陷。
   - **Cleanup**：只停止自己启动的临时进程、清理测试草稿数据，绝不删除任何 proof 留证产物。
2. **`.agents/skills/verify-<app>/features/`**：
   - `features/README.md`：功能总表（`Feature | Route | Test File | Status: tested | untested`）。
   - 为最核心的 3–5 个面向用户的功能各建一份文档（`features/<feature>.md`），统一包含：`## Sub-features`、`## How to get to it (user POV)`、`## Driving it with e2e`、`## Proof`、`## Charters`（格式 `slug|target|agent|一句话探索目标`，需登录则注明 `--session`）与 `## Gotchas`。

### 阶段 4：自治 Bug Bash（`e2e explore`）与双遍确定性验证

1. **按 Persona 与功能规划 Charters：** 编写 5–10 条简洁的一句话探索目标，覆盖核心功能及常见视角：首次上手用户、数值与文案核对、边界输入、刷新后状态持久化、异常报错路径与响应式/多窗口状态。
2. **执行 `e2e explore`（在已配置模型 / ACP provider 时）：**
   - 并发派发前先确认应用支持多 explorer 并行（固定端口 + `reuseExisting: true` 的共享 `server()`，或移动端为每个模拟器/仿真器配置独立 target）。
   - 执行 `<runner> e2e explore '<charter>' --target <target> --agent <agent> --output .e2e/bugbash/<slug>`（需登录加 `--session <name>`；如需控预算可加 `--max-steps`）。若我选的是纯 Locators 模式，则跳过探索并明确标注为未验证。
3. **研判发现并将确认 Bug 固化为 `bugbash` 复现用例：**
   - 合并所有 charter 的发现项，剔除已知非缺陷（explorer 自身局限、本地环境差异、预期设计、种子数据问题）并注明剔除理由。
   - 为每条剩余候选缺陷编写带 `bugbash` 标签的确定性复现测试（如 `{ tags: ['bugbash'] }`）并运行。**只有复现测试真正在该缺陷上跑失败，才可记为实锤确认的 Bug。**
   - 未修复的 `bugbash` 用例通过 `--exclude-tag bugbash` 排除在合并门禁之外；Bug 修复后移除 `bugbash` 标签，使其转正为长期回归测试。
4. **连续两遍证明确定性通过：**
   - 运行 `<runner> e2e list` 并确认退出码为 `0`。
   - **连续两遍**运行 `CI=1 <runner> e2e run --strict-cache --exclude-tag bugbash`，确认两遍均以退出码 `0` 通过，且零模型调用、零抖动（flakiness）、零跨用例状态污染。
   - 运行至少一条已映射的功能测试，并确认原有测试套件（Playwright / Vitest 等）依然完整通过。
5. **收尾清理但保留铁证：** 仅停止你启动的临时进程并清理草稿数据，完整保留 `.e2e/proof/` 与 Bug Bash 留证产物（同时提醒：录屏与截图不会自动打码，对外分享前需排查是否包含敏感信息）。

### 最终交付汇报

不要自动合并 PR。交付一份精炼报告，包含：
- 检测到的交互面、精确锁定的包版本与双模式 provider 配置
- 新增/修改的文件清单（`e2e.config.ts`、测试用例、`.e2e/cache/*.replay.yaml`、CI 配置、`.agents/skills/verify-<app>/`）
- 完整的双遍实测输出（`e2e list` + 连续两遍 `CI=1 e2e run --strict-cache --exclude-tag bugbash`）及既有测试套件状态
- 按顺序列出的 Bug Bash 结论：实锤 Bug（附失败的 `bugbash` 复现用例路径与证据）、本地无法验证的生产风险、按原因归类的剔除项，以及警告信息
```

---

### 2. 定期维护钩子——升级 `e2e` 并同步 `verify-<app>`

当 `e2e` 发布新版本，或应用路由、鉴权流程与核心功能发生漂移时，直接粘贴执行：

```
请在独立的 Git branch / worktree 中，对当前仓库执行一次 `e2e` 定期升级与防漂移维护：

1. **检查工作区并预览升级计划：** 运行 `git status`（如有未提交改动先停下来询问我），再运行 `<runner> e2e upgrade --dry-run`。如果 `@e2e-dev/electron` 或 `@e2e-dev/desktop` 已精确锁版，先核查 `e2e-inc/e2e` release notes 再决定是否升级。
2. **执行升级并阅读随包升级指南：** 运行 `<runner> e2e upgrade`（保持 `e2e` 与 `@e2e-dev/core` 版本完全一致），随后阅读 `node_modules/e2e/docs/upgrading.mdx` 与 `node_modules/e2e/docs/reference/`——严禁盲猜变更后的 API。
3. **修复配置、测试与“仍能编译但行为改变”的静默破坏：**
   - 运行 `<runner> e2e list` 修复所有 `INVALID_CONFIG` / `COLLECTION_ERROR`，并跑通类型检查（如配置了 `tsc --noEmit`）。
   - 对照 `node_modules/e2e/docs/upgrading.mdx` 中的 "Changes that still compile" 逐项人工核查（例如 `context.waitForScreen()`、`app.open({ restart: true })`、`DOMContentLoaded` 等待时机、Fetch `Headers` 读取方式）。
4. **刷新回放缓存并重验 `--strict-cache`：** 重新录制 `.replay.yaml` 会调用模型，因此**在去掉 `--strict-cache` 重录前先向我确认**。获批后在本地刷新失效录制，清理遗留的旧版 `.json` 录制（如有），审阅 `.replay.yaml` diff，并连续两遍证明 `CI=1 <runner> e2e run --strict-cache --exclude-tag bugbash` 全部通过。
5. **按路由与功能漂移同步 `.agents/skills/verify-<app>/`：** 对比近期路由与 UI 变更（本地可辅助运行 `<runner> e2e explore --changed-since origin/main --max-steps 4`），更新过时的启动命令、Locators、`features/README.md` 与探索 charters，最后重跑 **Doctor**（`e2e list` + `tests/smoke.e2e.ts`）与 **Cleanup**，保留所有 proof 留证产物。
```

---

## 说明

- **为什么双模式优于纯 CI 调 LLM 或纯脆选择器**：在每次 PR 的 CI 里直接调 LLM 既烧钱、又容易把 API Key 暴露给不可信工作流且结果不稳定；提交 `.e2e/cache/*.replay.yaml` 并用 `--strict-cache` 守门，可以让 CI 做到零模型、零密钥、高确定性，同时在本地保留 `@e2e-dev/acp` 自愈与 `e2e explore` 探索能力，界面真改版时一条命令即可刷新录制。
- **零密钥 CI 慎用未缓存的 `agent.assert`**：按 `e2e` 缓存文档约定，`--strict-cache` 约束的是 `agent.act`，而未命中完整页面录制的 `agent.assert` 仍会调用 judge 模型。若要保证 CI 彻底零模型密钥，请采用“已录制 `agent.act` + 精确 `expect()` Locators 断言”的组合。
- **与本仓其他 Prompt 的联动**：
  - 将 [Prompt 53（`.claude/skills/verify` 端到端自检）](53-claude-code-2026-twelve-workflows.md) 与 [Prompt 68（5 级铁证天梯）](68-poteto-five-tier-proof-ladder-and-attack-premise.md) 落地为跨 Web / Electron / Desktop / Mobile 的现成工程方案（`e2e-inc/e2e` 的 `create-verification-skill` 正是直接衍生自 `@poteto` 的 `pstack`）。
  - 可与 [Prompt 56（家庭多设备 AI 测试集群）](56-multi-device-home-agent-test-fleet.md) 搭配在真机 macOS / Windows / iOS 上运行，或与 [Prompt 59（过夜 Persona `/dogfood` 循环）](59-overnight-persona-dogfood-loop.md) 衔接做持续产品打磨。

## 出处

- 基于 [`e2e-inc/e2e`](https://github.com/e2e-inc/e2e)（`e2e@0.26.1+`）官方随包文档（`cache.mdx`、`ci.mdx`、`explore.mdx`、`subscriptions.mdx`、`upgrading.mdx`、`electron.mdx`、`desktop.mdx`、`coding-agents.mdx`）及官方 Skills（`skills/e2e/SKILL.md`、`skills/create-verification-skill/SKILL.md`）整理。
- 为 `oldwinter/token-maxxing-prompts` 原创编排的双语 Token-Maxxing 工作流（英文版见 [`prompts/76-e2e-verification-and-bugbash.md`](../../prompts/76-e2e-verification-and-bugbash.md)）。
- 局限性：需 Node 24.8+（或 Node 22.22.3+ / Web 场景下 Bun 1.4.3+）及可驱动的 UI/HTTP 交互面；`@e2e-dev/electron` 与 `@e2e-dev/desktop` 目前处于 experimental 阶段，需精确锁版；`@e2e-dev/desktop` 支持 macOS 13+（需开启 Accessibility 与 Screen Recording 权限）与已登录桌面会话下的 Windows 10+ x64。
