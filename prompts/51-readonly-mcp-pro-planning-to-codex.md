> 🌐 [简体中文原版](../zh-CN/prompts/51-readonly-mcp-pro-planning-to-codex.md) · [Back to README](../README.md)

# 51. Read-only production MCP + Web Pro planning to Codex execution

> Source: [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2100432539563569216) (Sep 17, 2026 · 116K views · 515 likes · 749 bookmarks; originally published in Simplified Chinese).

A legitimate quota-arbitrage workflow between ChatGPT Pro web (`GPT-6 Pro`, which carries its own separate weekly query pool—200/week on the $200 plan or 50/week on the $100 plan) and Codex: wrap your live server logs and database metrics behind a minimal-privilege, OAuth-authenticated **read-only MCP server**, connect it alongside GitHub in ChatGPT Pro web to run 40-minute deep architecture and cost planning, then click **Add to Codex** to execute verified optimizations for ~4% of weekly Codex quota instead of burning 14%+—with zero unofficial proxy ban risk.

**Copy-paste (English translation of both Chinese original steps):**

### Step 1 — Build the Minimal-Privilege Read-Only Production MCP Server

```
Add a read-only production business-data MCP Server for <project name> built for ChatGPT, so GPT-6 Pro can safely query real data across all <project name> servers. It must strictly enforce least privilege, read-only access, and full audit logging—it must never impact production performance and must never expose secrets or sensitive data.
```

### Step 2 — Handoff After Web Pro Deep Planning (`Add to Codex`)

Connect both your read-only Production MCP server and GitHub repository inside ChatGPT Pro web, let `GPT-6 Pro` spend ~40 minutes analyzing live production telemetry + source code to produce an optimization plan, click **"Add to Codex"**, and send:

```
Verify every recommendation here, implement all optimizations that are genuinely worth doing, and ship them together cleanly to production.
```

**Why This Workflow Works (Quota Arbitrage Without Policy Risk)**

- **Separate quota pools**: Heavy open-ended exploration, production log correlation, and architectural planning are the most token-hungry phases of engineering work. Running that phase inside ChatGPT Pro web uses your Pro web query allowance rather than burning ~10% of your weekly Codex quota—and completely avoids account-ban risks from unofficial reverse-proxy bridges.
- **Real production telemetry + source code**: Pairing a read-only production MCP server with the GitHub connector lets the web Pro model reason over *actual* database metrics, slow queries, server resource graphs, and real source files simultaneously rather than guessing from code alone.
- **High-leverage Codex execution**: Once the plan is concrete, Codex starts with clear targets and can verify and implement the optimizations at high reasoning for roughly ~4% of weekly quota instead of 14%+.

**Security & Operational Guardrails**

- Enforce read-only database roles (`SELECT`-only replicas or pre-aggregated views), strict row/time-range limits, query timeouts, rate limits, OAuth authentication, secret/PII redaction, and full access audit logs so MCP queries can never degrade production traffic or leak credentials.
- In Step 2, keep the explicit **"Verify every recommendation"** instruction so Codex validates every Pro-web claim against the live codebase and tests before modifying code.
- Compare with [Prompt 35 (Cut costs and waits)](35-cut-costs-and-waits.md) and [Prompt 45 (100x three-model pipeline)](45-100x-optimization-three-model-pipeline.md).

**Origin**

- [数字生命卡兹克 (@Khazix0918) on X](https://x.com/Khazix0918/status/2100432539563569216), Sep 17, 2026 — 116K views, 515 likes, 749 bookmarks.
- Both original Chinese prompts preserved verbatim in the [Simplified Chinese edition](../zh-CN/prompts/51-readonly-mcp-pro-planning-to-codex.md).
- Limit: quota numbers reflect ChatGPT Pro / Codex plan limits at publication time (Sep 2026); actual savings depend on your plan tier and repository size.
