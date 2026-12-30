# 🧰 Awesome Skills

[English](#english) | [中文](#中文)

---

<a id="english"></a>

## English

A universal AI Agent skill library. Each skill is a single `SKILL.md` file — load on demand, zero config.

Compatible with any AI Agent that reads local Markdown as system instructions (OpenClaw, Claude Code, Codex, Cursor, Cline, etc.).

### Skills

### 🤖 code-review-ProMax — Advanced Code Review + Direct Fix

Multi-dimensional code review: requirement completion, regression risk, edge cases, upstream/downstream impact. Outputs structured report with fix instructions. When user says "直接修复"/"fix", auto-switches to fix mode (`fix/` sub-skill) to apply fixes one by one.

**Triggers**: review this code / check my changes / any issues / 直接修复 / fix
**Shortcuts** (case-insensitive): `CRPM` / `CDRV` / `CRPX` / `CRP` / `CODR` / `CORD`

### 🏗️ fe-cli — Frontend Scaffolding

One-command project scaffolding with 9 templates:

| Sub-skill | Type | Triggers |
|---|---|---|
| `web` | Web SPA | website, SPA |
| `admin` | Dashboard | admin, dashboard |
| `h5` | Mobile H5 | mobile, H5 |
| `electron` | Desktop | Electron, desktop app |
| `tauri` | Lightweight desktop | Tauri, Rust desktop |
| `ssr` | Server-side | SSR, Next.js, Nuxt |
| `miniapp` | Mini Program | WeChat miniapp |
| `rn` | React Native | React Native, native app |
| `astro` | Static site | Astro, Gatsby, VitePress |

**Stack**: bun (fallback pnpm) / Sass / native fetch / Vite + TypeScript, shadcn-style UI kits

### 📸 screenshot-to-prompt — Screenshot to Implementation Prompt

Input: page screenshot. Output: structured page analysis + an implementation prompt ready for any coding agent. Not a code generator — a screenshot translator.

**Triggers**: analyze this page / generate implementation prompt / screenshot to prompt

### 📋 project-doc-analyst — Project Documentation Generator

Deep-read the entire codebase and generate engineering semantic asset documentation for both humans and AI. Staged by priority: P0 (project overview + technical architecture) → P1 (design rationale + product analysis + code examples), with optional docs and deep dives.

**Triggers**: analyze project / generate docs / project documentation / code analysis / architecture analysis / architecture diagram

### 🚀 project-onboarding — Project Onboarding Guide

Help experienced developers quickly onboard onto unfamiliar projects. Three-stage output: quick overview (10-min project map) → deep dive → targeted dev assistance. Covers dev workflow, engineering standards, API integration, component system, environment/deployment, team collaboration. Supports frontend web, backend services, desktop apps (Electron/Tauri), mini programs, and mobile apps.

**Triggers**: onboard / project handover / quick start / how to develop / how to run

### 🎯 skill-creator-ProMax — Full-cycle Skill Creator

Full-cycle Skill creator from idea to file. Helps users design, iterate, and generate production-ready Agent Prompts through multi-turn conversation, then outputs multi-platform Skill files (OpenClaw, Claude Code, Cursor, Cline, etc.). Four stages: positioning → complete Prompt → iteration → file generation.

**Triggers**: create skill / design skill / new skill / skill prompt / agent prompt / system prompt

### 🔍 skill-review-pro — Expert Skill Reviewer

Modular Skill QA system. Evaluates Skills through static analysis + behavioral testing + scoring. Supports 6 modes: full review, direct fix (lightweight review → fix report), opinion validation (verify user-provided fix suggestions), fix execution, stability benchmark, and publish check (verify ClawHub publishes: version/content/sha against `clawhub inspect`). Uses Policy Inheritance architecture to match review strategies by Skill type (engineering/cognition/workflow).

Bundled `scripts/skill_audit.py` runs a deterministic repo-wide audit (frontmatter integrity, relative-path references, trigger conflicts, README coverage) — run it before a full review to locate targets fast; it never replaces scoring. Bundled `scripts/publish_check.py` verifies ClawHub publishes (local version == remote latest, remote content byte-identical to SKILL.md, changelog commit sha match).

**Triggers**: review skill / evaluate skill / improve skill / validate fix suggestions / skill score / skill quality check / repo audit / publish check

### 📕 rednote-creator — Xiaohongshu Content Creation Pipeline

Topic planning, copywriting, title generation, multi-image cover generation, publishing strategy, and one-click publish. Covers 6 hot niches (beauty & skincare, fashion & OOTD, fitness & weight loss, food & restaurants, travel guides, home & organization) with built-in viral patterns, title formulas, cover strategies, and posting rhythms. AI-speak blacklist ensures human-like writing. Supports autoglm-generate-image-seedream for covers + autoglm-browser-agent for one-click publishing.

**Triggers**: 发小红书 / 写小红书 / rednote / 小红书笔记 / 小红书文案 / post to xiaohongshu / xiaohongshu post / rednote post

### 🧮 context-budget-analyzer — Agent Context Budget Analyzer

Analyzes where an Agent session's context budget actually goes. Categorizes session content into 7 buckets (system instructions / task goals / constraints / tool outputs / history / intermediate reasoning / state), estimates token distribution (bundled scripts: `estimate_tokens.py` + `analyze_session.py` for deterministic parsing of OpenClaw/JSONL transcripts; `analyze_usage.py` reconstructs the real context trajectory from official usage fields (Claude Code `message.usage`, continuous semantics with compaction-drop detection; OpenClaw `*.trajectory.jsonl` `model.completed.usage`, run-based semantics without cross-run drop false positives, plus a v1.6 last-run context composition breakdown — system prompt / tool schemas / messages by chars, per-role distribution, top-message locations, and a v1.7 tool-schema utilization check (loaded-but-unused tools, their share of schema chars, aggregated by name prefix — telling "clean giant tool outputs" from "trim the toolset")), and a v1.8 multi-file fleet mode (per-file reports + median/min/max aggregate via `{results, skipped, fleet}` JSON) with a cacheRead sanity guard (implausible input+cacheRead points from provider-side cross-session cache accumulation are excluded from stats and reported explicitly — validated against 374 local trajectories where 254 showed impossible 24M-38M peaks vs ≈19k tokens of actual compiled message chars) and flags suspected-compaction drops; `audit_constraints.py` grades constraint visibility (lost / at-risk / visible) with usage-drop correlation — a deterministic Governance-Decay screen), detects pollution patterns (giant tool outputs, repeated reads, zombie assumptions, unanchored constraints, missing external state, governance decay), previews what auto-compaction would lose, and delivers 4-tier governance advice (verbatim-keep / structured / pointer-only / discardable).

**Triggers**: analyze context / context budget / where did my tokens go / compaction risk / constraint audit / 会话太长了 / 上下文污染 / 约束丢失

### 🛡️ mcp-server-audit — MCP Server Config Security Auditor

Collects MCP server configs from all major hosts (Claude Code / Codex / Cursor / Windsurf / project `.mcp.json`) into one evidence report, deterministically flags risk shapes per server (shell-wrapped execution / package-runner remote code fetch / credentials in URL / plain HTTP / env exposure surface / command-injection traces), then analyzes exposure contextually and delivers tiered findings with executable hardening fixes. Audits what the config grants to the Agent — not the server's code quality. Bundled `collect_mcp.py` is read-only, never executes servers, and redacts all env/header values.

**Triggers**: mcp audit / mcp security review / check mcp servers / mcp config review / MCP 审计 / MCP 安全

### ✍️ git-author-guard — Git Commit Identity Guard

Keeps git commit authorship honest in sandboxed / agent shells. `detect` mode reports the silent `GIT_AUTHOR_*` / `GIT_COMMITTER_*` environment overrides that beat `git config` on every commit (a classic sandbox trap: you configured `user.name`, commits still get signed as a bot identity), and prints the safe `env -u ...` commit command; `scan` mode audits recent commits and lists any whose author does not match the expected identity before you push (author-only by default — GitHub web-UI squash merges legitimately set committer to GitHub; use `--include-committer` for a full audit). Bundled script is read-only: never commits, pushes, or rewrites history.

**Triggers**: 提交署名 / git 身份 / 署名检查 / commit 作者 / author check / GIT_AUTHOR / push 前核验

### 🔎 scheduled-task-autopsy — Scheduled Task Forensics

Diagnoses enabled-but-silent scheduled tasks with three independent evidence paths instead of trusting the task's own reporting: `commits` (repo commit timestamps prove execution), `hourly` (per-hour counts of model/tool events in app logs — idle baseline ≈240 heartbeat lines/h vs. a real-run burst; logs named by UTC date, JSON-escaped; `--task-hour HH` auto-verdicts burst-vs-median for the scheduled hour), and `mtime` (staleness of the output file). A fresh mtime + missing user report points at the delivery channel (invalid notification session → delivery_target_unavailable). Read-only bundled script.

**Triggers**: 定时任务没跑 / 定时任务没产出 / 调度器坏了 / 日报没收到 / cron 没触发 / task didn't run / scheduled task silent

### 📤 feishu-doc-export — Feishu Docx → Markdown

Exports Feishu docx documents (incl. wiki node auto-resolution; accepts full feishu URLs) to Markdown or plain text via the Open API directly — no SDK, no browser login. Walks the paginated block tree and renders headings, bullet/ordered/todo lists, quotes & callouts, code fences with language tags, Markdown tables (row-major cell assembly, first row as header), inline bold/italic/code/link styles; wiki tokens resolve via get_node (docx only). Requires app credentials the doc is visible to; on 403/99991672 it stops and asks for collaborator access instead of retrying. Read-only. Verified on a real 569-block doc with zero content loss.

**Triggers**: 导出飞书文档 / 飞书文档转 markdown / 读飞书文档 / feishu doc export / 飞书 wiki 导出

### 🧿 fix-dedupe — Pre-Fix Duplicate Check

Before writing a fix, check whether somebody already fixed it — and how. `commits` scans ALL refs for keyword commits (fix/hotfix/patch + domain words) in the recent window; `inflight` lists candidate fixes sitting ahead of the base on unmerged branches (the usual blind spot: the fix landed on the incident branch or a feature branch, not main); `--since-days N` suppresses stale branches that only add noise. Includes `mr_search.sh` wrapping `gh pr list --search` / `glab api merge_requests?search=` (id, title, target branch, author; GitLab `--global` searches all token-visible projects). Guided decision: if a standard fix already exists, do not ship a second competing mechanism — cherry-pick the original commit (keep the author) only to fill an unreached branch. Read-only; run `git fetch --all` first.

**Triggers**: 修复查重 / 有没有人修过 / 重复修复 / fix dedupe / 查在途修复 / 合并前查重 / before I write a fix

### 🗞️ arxiv-daily-scan — Daily arXiv Triage

Fixes the daily "scan arXiv, keep only what matters" ritual into one command: fetches the newest entries in chosen categories, scores title+abstract against keyword groups (`agent,harness|scaffold,eval` — comma groups, `|` synonyms, one hit per group; `--keywords-file` persists a per-project profile, one group per line), dedupes against a seen-file (new ids appended automatically, version-suffix-aware), and writes a Markdown digest sorted by star score. `--max` must cover a full day of submissions in the categories (default 200) or same-day older submissions are silently missed. Verified on the real API: first run scored 8/20, second run deduped 20/20. Script pre-screens only — inclusion decisions stay human.

**Triggers**: arxiv 扫描 / 论文分诊 / 每日论文 / arxiv digest / 论文去重 / paper triage

### ⏲️ verify-date-audit — Verification Date Auditor

Content repos that annotate facts with 「最后核验：YYYY-MM-DD」-style dates drift silently. Walks a Markdown tree, extracts every date-stamped verification marker, and grades staleness: per-file entry counts with oldest-age ranking, WARN beyond `--warn-days`, FAIL beyond `--fail-days` (exit 1), optional Markdown report. `--exclude-prefix` (e.g. `- `) separates reference-list verification dates from article-level notes — they deserve different re-check cadences. First real run (102 files, 54 entries) surfaced 25 overdue items — oldest 112 days. Read-only except the optional report; schedules re-verification, does not validate content.

**Triggers**: 核验日期巡检 / 核验过期 / 事实过时检查 / verify dates / staleness audit / 哪些内容该重新核验

### 🚧 approval-safe-ops — Write Hygiene for Approval-Gated Agents

For agents running in approval-required permission modes where writes outside workspace roots and `rm` commands trigger human prompts — and unattended runs stall until timeout. Codifies prevention rules validated across consecutive unattended runs: temp files under the workspace `.tmp/` (never `/tmp`), `git clean -fdx` instead of `rm`, preflight target validation with bundled `check_paths.py` (OK/OUTSIDE verdict per path), and switch-instead-of-wait when a prompt appears. Read-only script; the stance is to avoid *generating* approval-needing operations, not to bypass approvals that genuinely need a human.

**Triggers**: 审批门 / 免审批 / 写操作审批 / 无人值守超时 / approval prompt / sandbox write / rm 被拦 / 需审批模式 / 卡审批

### 📦 pr-ship-flow — GitHub Squash-PR One-Command Shipping

The daily "branch → push → PR → squash-merge → cleanup → back to base" chain in one command, with guards at three known failure points: agent-shell `GIT_AUTHOR_NAME/EMAIL` env vars silently hijack commit authorship (refuses to ship when branch-tip author ≠ repo identity, with a copy-pasteable fix), inline PR bodies break shell parsing (body must be a Markdown file), and post-merge the clone must return to base and fast-forward. A committed `.ship-author` file in the repo root declares the authorship convention so daily calls need no flags. `--dry-run` prints the sequence; needs authenticated `gh`. Validated across 30+ real squash merges.

**Triggers**: 发 PR / 提交 PR 并合并 / squash 合并 / ship PR / pr 全流程 / 合并后清理 / 分支收尾 / 防作者劫持

### 🧭 dev-mentor — Cross-Domain Learning Companion

Helps experienced developers learn unfamiliar domains by building a full project from zero to production via continuous conversation. First batch: backend (TypeScript/Go/Python), databases, server deployment (Docker/Nginx/HTTPS/CI-CD), Rust systems programming. Auto-detects existing skills, uses analogies from known domains, explains technical terms on first use.

**Triggers**: learn backend / learn Rust / build project from scratch / teach me to code

### 📝 english-assessment — Interactive English Proficiency Assessment

Companion-style English proficiency assessment at college level (CEFR B1-C2). Randomly generated test papers (default 25-40 questions or quick 21, 7-10 question types drawn from a pool of 12, 100 points total) covering vocabulary translation, grammar fill-in, multiple choice, error correction, reading comprehension, Chinese-to-English translation, and more. Adaptive difficulty based on history: persistent strengths get harder, weak areas get more questions. Questions are answered one by one with silent grading, then a score and weakness analysis. Supports a wrong-answer bank (local storage, auto-cleanup), wrong-answer retest, explanations, full-paper deep analysis, progress tracking, and data import/export.

**Triggers**: 开始英语测评 / 英语测试 / 测一下英语 / start English assessment / quick assessment / wrong-answer retest / show wrong answers

### 🏠 renovation-143m — 143㎡ Dedicated Renovation Assistant

Long-term renovation design system bound to one fixed floor plan: a ~143㎡ upgrade home with 3 bedrooms, 2 living areas, 2 bathrooms (both opening to public areas), 1 kitchen, and 1 south balcony. Includes a geometry/circulation validation engine (PASS/FAIL/UNKNOWN), a requirement version registry (REQ-IDs with confirmed/preferred/pending/rejected states), and a strict design-then-render pipeline: 2D layout → size & circulation checks → feasibility review → 3D rendering → reverse visual audit. Covers inspection, style research (live web search), space design, storage allocation, plumbing/electrical, appliances, materials, budgeting, pitfall avoidance (30-item checklist), and confirmed renovation intents (walk-in closet removal, urinal in the dining-side bathroom, north equipment platform legally opened up, semi-open office/gaming zone). No generic advice; unverified dimensions are always flagged.

**Triggers**: 143装修 / 装修规划 / 验房 / renovation planning / home inspection / renovation style / storage design / lighting plan / renovation budget / AI rendering

### ✅ todo-list-promax — Personal Todo System

Permanent, loss-proof todo management. Auto-captures todos from chat (text/image/attachment), parses time & priority, pushes unfinished reminders daily at 9 PM. Supports 4 priority levels (P0-P3), natural language triggers, and complete/delete/modify operations.

**Triggers**: TODO: / 帮我记录一下 / remind me / 别忘了 / TODOLIST / what's left today / anything pending / show todos

### Installation

**Git Clone:**

```bash
git clone https://github.com/z-Zihan/awesome-skills.git
```

**SKILL.md Format:**

```yaml
---
name: skill-name          # Unique identifier, kebab-case
version: "1.0.0"         # SemVer, increment manually when modifying
homepage: https://...     # Repo URL (optional)
description: >            # Triggers + description + NOT for boundary
  ...
---

# Skill Title

Prompt body...
```

- `name` — Unique identifier, also used as ClawHub slug
- `version` — Semantic version (SemVer), increment manually when modifying skill content, to compare local vs ClawHub versions
- `description` — Contains trigger words and NOT for boundary, key field for skill matching

Place `SKILL.md` in your Agent's skill directory:

| Agent | Install Path | Format |
|---|---|---|
| OpenClaw | `~/.openclaw-autoclaw/skills/<name>/` | ✅ Native |
| Claude Code | `~/.claude/skills/<name>/` | ✅ Native |
| Codex | `~/.codex/skills/<name>/` | ✅ Native |
| Cursor | `.cursor/rules/<name>.md` | ✅ Native |
| Cline | `.clinerules` | ✅ Native |

> 💡 All five platforms share the same SKILL.md format (YAML frontmatter + markdown prompt) — zero conversion needed.

**ClawHub (OpenClaw users):**

```bash
openclaw skills install code-review-ProMax
openclaw skills install fe-cli
openclaw skills install screenshot-to-prompt
openclaw skills install project-doc-analyst
openclaw skills install project-onboarding
openclaw skills install skill-creator-ProMax
openclaw skills install skill-review-pro
openclaw skills install dev-mentor
openclaw skills install context-budget-analyzer
openclaw skills install delivery-spec-audit
openclaw skills install rednote-creator
openclaw skills install english-assessment
openclaw skills install todo-list-promax
openclaw skills install renovation-143m
openclaw skills install git-author-guard
openclaw skills install scheduled-task-autopsy
openclaw skills install feishu-doc-export
openclaw skills install fix-dedupe
openclaw skills install arxiv-daily-scan
openclaw skills install verify-date-audit
openclaw skills install approval-safe-ops
openclaw skills install pr-ship-flow
openclaw skills update --all
```

**Manual install (Claude Code / Codex):**

```bash
# Claude Code
ln -s ~/path/to/awesome-skills/todo-list-promax ~/.claude/skills/todo-list-promax

# Codex
ln -s ~/path/to/awesome-skills/todo-list-promax ~/.codex/skills/todo-list-promax
```

Restart your Agent after installing.

### Architecture

This is not a loose collection of Skills — it's a layered design system with clear responsibility boundaries:

```
skill-creator-ProMax (generate)
        ↓
  skill-review-pro (evaluate & verify)
        ↓ (fails)
  fix loop (built into review-pro)
        ↓ (passes)
  ready to publish
```

| Skill | Responsibility | NOT for |
|-------|---------------|---------|
| **skill-creator-ProMax** | Architecture design + multi-platform file generation + review guidance | Testing / Scoring / Fixing |
| **skill-review-pro** | Static review + behavioral testing (adversarial/boundary/ambiguity) + scoring + fixing | Generation / Design |
| **code-review-ProMax** | Code change risk review + direct fix mode | Skill quality evaluation |

**Principles**: No boundary crossing between Skills. Modular on-demand loading. Stage-driven workflow with explicit pause/rollback. Fix loop with regression verification.

### Versioning

**版本号来源**：SKILL.md frontmatter 的 `version` 字段是唯一版本来源，CI 不生成版本号。

**更新流程**：
1. 修改 SKILL.md 内容
2. 手动 bump `version` 字段
3. push main → CI 自动校验版本号（必须大于 ClawHub 最新版）→ 发布

**版本号规则**：

| 改动类型 | 版本变化 | 示例 |
|---------|---------|------|
| 小修（修 bug、补细节） | patch +1 | 2.0.0 → 2.0.1 |
| 加功能、改流程 | minor +1 | 2.0.1 → 2.1.0 |
| 大重构、不兼容变更 | major +1 | 2.1.0 → 3.0.0 |

**忘了 bump 怎么办？** CI 会拦截并报错，提示版本号未增长，补上再推即可。

**全量发布**（所有 skill 重发一遍）：推 tag 触发，如 `git tag v2.0.0 && git push origin v2.0.0`

### Contributing

1. Create a folder + `SKILL.md` with YAML frontmatter
2. Push to `main` — auto-published via GitHub Actions

**SKILL.md Writing Standards**：

- **Bilingual required**: All content must include both Chinese and English
- **Frontmatter description**: Chinese only (ClawHub card displays Chinese first)
- **Headings**: Chinese first, English after, separated by `/`, e.g. `## 标题 / English Title`
- **Body content**: Chinese first, English follows
- **Self-check after edits**: All headings and paragraphs are bilingual, new sections have English translations, description remains Chinese only

---

<a id="中文"></a>

## 中文

通用 AI Agent 技能库。一个 skill 就是一份 `SKILL.md`，按需加载，开箱即用。

适用于任何支持读取本地 Markdown 作为系统指令的 AI Agent（OpenClaw、Claude Code、Codex、Cursor、Cline 等）。

### Skill 一览

### 🤖 code-review-ProMax — 高级代码审查 + 直接修复

多维度代码审查：需求完成度、回归风险、边界情况、上下游影响。输出结构化结论，含修复指令。支持变更意图识别、风险推导链、审查置信度。用户说"直接修复"时自动切换到修复模式（`fix/` 子 skill），逐条 apply 修复。

**触发词**：review 代码 / 帮我看看改动 / 代码有没有问题 / 直接修复 / fix
**快捷命令**（不区分大小写）：`CRPM` / `CDRV` / `CRPX` / `CRP` / `CODR` / `CORD`

### 🏗️ fe-cli — 前端项目脚手架

一键创建规范化前端项目。支持 9 种类型：

| 子 Skill | 类型 | 触发词 |
|---|---|---|
| `web` | Web SPA | 官网、SPA |
| `admin` | 后台管理 | 后台、Admin |
| `h5` | 移动端 H5 | H5、移动端 |
| `electron` | 桌面应用 | Electron、桌面 |
| `tauri` | 轻量桌面 | Tauri、Rust 桌面 |
| `ssr` | 服务端渲染 | SSR、Next.js、Nuxt |
| `miniapp` | 小程序 | 微信小程序 |
| `rn` | React Native | RN、原生移动 |
| `astro` | 静态建站 | Astro、Gatsby、VitePress |

**技术栈**：bun（备选 pnpm）/ Sass / native fetch / Vite + TypeScript，shadcn 系 UI 组件库

### 📸 screenshot-to-prompt — 截图转实现 Prompt

输入页面截图，输出页面结构识别 + 可发给 coding agent 的实现 prompt。不是代码生成器，是截图翻译器。

**触发词**：帮我分析这个页面 / 生成实现 prompt / 截图转实现

### 📋 project-doc-analyst — 项目文档生成

深度阅读代码仓库，输出面向人类和 AI 的工程语义资产文档套件。按优先级分阶段生成：P0（项目总览 + 技术架构）→ P1（设计原因 + 产品分析 + 代码示例），支持可选文档和复杂专题深挖。

**触发词**：分析项目 / 生成文档 / 项目文档 / 代码分析 / 项目架构分析 / 架构图 / 调用链图 / 数据流图

### 🚀 project-onboarding — 项目接手指南

帮助有经验的开发者快速接手陌生项目。分三阶段输出：快速总览（10 分钟建地图）→ 深入专项 → 定向开发辅助。覆盖开发流程、工程规范、API 集成、组件体系、环境部署、团队协作等。支持前端 Web、后端服务、客户端（Electron/Tauri）、小程序、移动端。

**触发词**：接手项目 / 项目上手 / 快速上手 / 新人接手 / onboarding / 如何开发 / 项目怎么跑

### 🎯 skill-creator-ProMax — Skill 全流程创建器

从想法到 Skill 文件的全流程创建器。通过多轮对话帮助用户设计、打磨并生成高质量的 Agent Prompt，最终输出可直接使用的多平台 Skill 文件（OpenClaw、Claude Code、Cursor、Cline 等）。四阶段：定位 → 完整 Prompt → 迭代优化 → 文件生成。

**触发词**：生成 skill / 创建 skill / 设计 skill / 新建 skill / skill prompt / agent prompt

### 🔍 skill-review-pro — Skill 质量评审专家

模块化 Skill 评审 QA 系统。通过静态审查 + 行为测试 + 评分，对 Skill 进行专业评审。支持 6 种模式：完整评审、直接修复（轻量审查→修复报告）、意见验证（验证用户修复意见有效性）、修复执行、稳定性 Benchmark、发布核验（对照 `clawhub inspect` 核验 ClawHub 发布结果：版本/内容/sha 三项一致）。基于 Policy Inheritance 架构，按 Skill 类型（engineering/cognition/workflow）匹配评审策略。

附带 `scripts/skill_audit.py` 全库体检脚本（frontmatter 完整性 / 相对路径引用 / 触发词冲突 / README 收录四项确定性检查），完整评审前可先跑一遍快速定位问题；体检结果不替代评分。附带 `scripts/publish_check.py` 发布核验脚本（本地版本=线上最新、线上内容与 SKILL.md 逐字节一致、changelog commit sha 匹配三项确定性比对）。

**触发词**：评审 skill / 测评 skill / 改进 skill / 验证修复意见 / skill 评分 / skill 质量检查 / 全库体检 / 发布核验

### 📕 rednote-creator — 小红书内容创作全流程

选题策划、文案写作、标题生成、多图封面生成、发布策略和一键发布。覆盖6大热门赛道（美妆护肤、穿搭时尚、减脂健身、美食探店、旅行攻略、家居收纳），内置赛道爆款规律、标题公式、封面策略和发布节奏。AI味黑名单确保文案说人话。支持 autoglm-generate-image-seedream 生图 + autoglm-browser-agent 一键发布。

**触发词**：发小红书 / 写小红书 / 小红书笔记 / rednote / 小红书文案 / 发笔记 / 发种草 / 发攻略

### 🧮 context-budget-analyzer — Agent 上下文预算分析器

分析一次 Agent 会话的上下文预算花在了哪里：按七类归组（系统指令/任务目标/约束/工具输出/对话历史/中间推理/状态记忆）估算 Token 分布，识别五类污染模式（巨型工具输出、重复读取、僵尸假设、约束裸奔、无状态裸奔），预演自动压缩会丢什么，并给出四层处置治理建议（原文保留/结构化/留指针/可丢弃）。v1.1 起附带确定性脚本（`estimate_tokens.py` 估算 + `analyze_session.py` 解析 OpenClaw/JSONL 会话并输出七类预算表），v1.2 新增 `analyze_usage.py`：直接读取官方 usage 计量字段还原真实上下文增长轨迹并检测疑似压缩骤降点，v1.5 起双格式支持——Claude Code（连续上下文语义）与 OpenClaw trajectory（按轮 run 语义，轮间下降是重编译而非压缩，不做跨轮骤降误报），v1.6 进一步给出末轮 context.compiled 构成——系统提示/工具 schema/对话消息三块的字符占比、按角色分布与最大消息定位，直答「这一轮上下文被什么吃掉」，v1.7 再加工具 schema 利用率（加载未用的工具数量/字符占比/前缀聚合，区分「先清理工具输出」还是「先精简工具集」）；v1.8 支持多文件 fleet 汇总（逐文件报告 + 中位数/极值聚合表，`--json` 输出 `{results, skipped, fleet}`）并新增 cacheRead 异常防护（input+cacheRead 超窗口×8 且 ≥2M 的不可能值判定为 provider 跨会话累计缓存，剔除出统计并在报告明示——实测 374 条本机轨迹中 254 条存在 24M-38M 异常峰值，而同 run 编译消息字符折算仅 ≈19k tokens）；v1.4 的 `audit_constraints.py` 进一步解析压缩摘要行，对照判定每条约束是「被压缩丢弃」还是「被摘要救回」，输出「压缩摘要对照」清单直答「压缩丢掉了什么」；脚本不可用时自动退回人工估算。

**触发词**：分析上下文 / 上下文预算 / Token 都花在哪了 / 压缩会丢什么 / 会话太长了 / 上下文污染

### 🛡️ mcp-server-audit — MCP Server 配置安全审计器

把本机各宿主（Claude Code / Codex / Cursor / Windsurf / 项目级 `.mcp.json`）的 MCP server 配置集中采集成一份证据报告，对每个 server 确定性标记风险形态（shell 包装执行 / 包管理器拉取远端代码 / 凭据写进 URL / 明文 HTTP / 环境变量暴露面 / 命令注入痕迹），再由 Agent 结合部署语境逐条做暴露面分析，输出分级清单与可执行的加固建议。审查的是「配置给了 Agent 什么能力」，不是 server 的代码质量。附带 `collect_mcp.py` 只读采集脚本：不执行任何 server、不发网络请求、env 与 header 值全部打码只留键名。设计依据 MCPHallu（arXiv:2611.07689）的实测结论——正确工具混入语义重叠的混淆工具后通过率从 84.7% 跌到 32.3%，暴露面本身就在制造失败，最小能力集是第一道防线。

**触发词**：MCP 审计 / MCP 安全 / 检查 MCP 配置 / MCP server 审查 / mcp 配置体检 / mcp audit

### ✍️ git-author-guard — Git 提交署名守卫

管住沙箱/Agent shell 里的提交署名。`detect` 模式检测四个 `GIT_AUTHOR_*` / `GIT_COMMITTER_*` 环境变量对 `git config` 身份的静默覆盖（经典陷阱：`user.name` 配得好好的，提交却署成了机器人身份），并给出带 `env -u ...` 前缀的安全提交命令；`scan` 模式在 push 前扫描近期提交，列出作者不符合期望身份的提交（默认只核 author——GitHub 网页 squash 合并把 committer 记为 GitHub 属预期，全查加 `--include-committer`）。附带脚本只读：不提交、不推送、不改写历史。

**触发词**：提交署名 / git 身份 / 署名检查 / commit 作者 / author check / GIT_AUTHOR / push 前核验

### 🔎 scheduled-task-autopsy — 定时任务法医诊断

「显示启用却没产出」的定时任务用三路独立物证定位断点，不信任任务自己的汇报：`commits`（仓库提交时间戳证明执行过）、`hourly`（应用日志按小时统计模型/工具事件——空闲基线约 240 行心跳/小时，真实运行是爆发；日志按 UTC 日期分文件、JSON 转义存储）、`mtime`（输出文件多久没更新）。mtime 新鲜但用户没收到 = 投递通道问题（通知绑定的会话失效会报 delivery_target_unavailable）。附带脚本只读。

**触发词**：定时任务没跑 / 定时任务没产出 / 调度器坏了 / 日报没收到 / cron 没触发 / task didn't run / scheduled task silent

### 📤 feishu-doc-export — 飞书文档导出 Markdown

把飞书 docx（含 wiki 节点自动解析）直接走 Open API 导出为 Markdown 或纯文本——不依赖 SDK、不依赖浏览器登录态。分页拉全量 block 树并渲染：标题层级、无序/有序/待办列表、引用与 callout（转 blockquote）、带语言标签的代码块、Markdown 表格（行主序组装、首行表头）、行内加粗/斜体/行内码/链接；wiki token 经 get_node 解析（仅 docx）。需要文档对该应用可见的应用凭证；403/99991672 时停下请文档所有者加协作者，不重试。脚本只读。已在真实 569 block 文档上实测零丢失。

**触发词**：导出飞书文档 / 飞书文档转 markdown / 读飞书文档 / feishu doc export / 飞书 wiki 导出

### 🧿 fix-dedupe — 写修复前的查重守卫

动手写修复前，先确认「这个问题是不是已经有人修了、用什么方式修的、修在哪」。`commits` 扫全部引用的关键字提交（fix/hotfix/patch+领域词）；`inflight` 列出「超前于基线、还没合」的在途候选修复——最常见的漏网处是修复只落在出事分支或某个 feature 分支上。决策指引：标准修法已存在就不要引入第二种（只向未到达的分支 cherry-pick 原提交、保留原作者补缺口）。只读；先 `git fetch --all` 再跑。

**触发词**：修复查重 / 有没有人修过 / 重复修复 / fix dedupe / 查在途修复 / 合并前查重 / before I write a fix

### 🗞️ arxiv-daily-scan — arXiv 每日选题分诊

把「每天扫 arXiv、只看相关方向」的手工流程固化成一条命令：拉取指定类目最新条目，按关键词组打分（逗号分组、`|` 同义词，命中一组 1 分），与 seen 文件去重（新 id 自动回写、按去掉版本号的编号匹配），输出按星级降序的 Markdown 摘要。真实 API 双跑验证：首跑 8/20 入选、次跑 20/20 去重。脚本只做初筛，是否纳入由人判断。

**触发词**：arxiv 扫描 / 论文分诊 / 每日论文 / arxiv digest / 论文去重 / paper triage

### ⏲️ verify-date-audit — 核验日期巡检

给事实标了「最后核验：YYYY-MM-DD」的内容仓库，这些日期会悄悄过期。遍历 Markdown 树提取所有带日期的核验标记，按账龄分级：每文件条目数与最老账龄排行、超 `--warn-days` 记 WARN、超 `--fail-days` 判 FAIL（退出码 1）、可选 Markdown 报告。真实仓库首跑（102 文件、54 条）即发现 25 条超期——最老 112 天。除可选报告外只读；它调度「重新核验」，不判断内容现在是否正确。

**触发词**：核验日期巡检 / 核验过期 / 事实过时检查 / verify dates / staleness audit / 哪些内容该重新核验

### 🚧 approval-safe-ops — 审批门环境的写操作卫生

「需审批」权限模式下，往工作区外写文件和 `rm` 命令会弹人工审批，无人值守运行就会卡到超时整轮失败。固化一组经过连续多轮真实无人值守运行验证的预防规则：临时文件一律写工作区根下 `.tmp/`（禁 `/tmp`）、`git clean -fdx` 代替 `rm`、附带 `check_paths.py` 写前校验目标路径（逐条 OK/OUTSIDE）、弹审批后换方式不等待。立场是**不产生需要批准的操作**，而不是绕过真正需要人批准的动作。脚本只读。

**触发词**：审批门 / 免审批 / 写操作审批 / 无人值守超时 / approval prompt / sandbox write / rm 被拦 / 需审批模式 / 卡审批

### 📦 pr-ship-flow — GitHub squash-PR 一条命令收尾

把每天重复的「分支→推送→建 PR→合并→清理→回 main」链固化成一条命令，并在三个已知翻坑点设守卫：agent shell 的 `GIT_AUTHOR_NAME/EMAIL` 环境变量**静默劫持提交作者**（分支 tip 作者 ≠ 仓库身份即拒发，附可直接复制的修复命令）、长中文正文内联传参会炸 shell（正文必须是 Markdown 文件）、合并删分支后本地停在旧分支。`--dry-run` 打印命令序列；需已认证 `gh`。30+ 次真实合并验证。

**触发词**：发 PR / 提交 PR 并合并 / squash 合并 / ship PR / pr 全流程 / 合并后清理 / 分支收尾 / 防作者劫持

### 🧭 dev-mentor — 跨领域学习伴侣

帮助有经验的开发者学习不熟悉的领域，通过连续对话从零完成项目的完整生命周期。首批支持：后端开发（TypeScript/Go/Python）、数据库、服务器部署（Docker/Nginx/HTTPS/CI-CD）、Rust 系统编程。自动识别用户已有经验，不重复教，用类比教学。专业名词自带解释，代码使用最新技术栈和最佳实践。

**触发词**：学后端 / 学 Rust / 从零做项目 / 前端学后端 / 教我做项目 / 带我开发

### 📝 english-assessment — 交互式英语水平测评

陪伴式大学英语水平（CEFR B1-C2）交互式测评。支持三种模式：默认测评（25-40题）、快速测评（约21题）、错题重测（10题）。每卷从12种题型中随机选7-10种，覆盖词汇翻译、语法填空、选择题、句子改错、阅读理解、中译英翻译等，总分100分。基于历史数据自适应难度：持续强项提难度，薄弱项多出题。内容覆盖各专业领域。全程静默判分，完成后输出得分与弱项分析。支持错题集（本地持久化、自动清理）、错题重测、查看错题讲解、全部考题深度解析、学习进度追踪、数据导入导出。

**触发词**：开始英语测评 / 英语测试 / 测一下英语 / 快速测评 / 错题重测 / 看错题 / 学习进度 / 导出数据

### 🏠 renovation-143m — 143㎡专属装修助手

基于固定户型（三室两厅两卫一厨一阳台改善型住宅，双卫均公共化）的长期装修设计系统。内置户型几何模型与动线校验引擎（PASS/FAIL/UNKNOWN 分级）、装修需求版本管理（REQ 编号 + 已确认/倾向/待确认/已否决五态追踪）、「先二维设计→尺寸动线校验→可行性审查→再3D生图→反向视觉审查」闭环流水线。覆盖验房、风格研究、空间设计、收纳分配、水电灯光、家电材料、预算规划、避坑（30条）、AI生图全流程。已登记改造需求：主卧取消衣帽间、餐厅旁公卫加小便池、原主卫改公共入口、北侧设备平台合法打通、客厅半开放办公电竞区。所有分析绑定本户型，不提供泛通用建议；未经核实的数据一律标注待确认。

**触发词**：143装修 / 专属装修助手 / 装修规划 / 验房 / 装修风格 / 收纳设计 / 水电规划 / 灯光规划 / 家电规划 / 材料选择 / 预算规划 / 装修避坑 / AI效果图

### ✅ todo-list-promax — 个人待办事项系统

永久不丢失的待办事项管理。自动从聊天中捕获待办（文字/图片/附件），智能解析时间与优先级，每日晚上 9 点主动推送未完成提醒。支持四级优先级（P0-P3）、多种自然语言触发、完成/删除/修改操作。

**触发词**：TODO: / 帮我记录一下 / 记一下 / 别忘了 / 提醒我 / TODOLIST / 今天还有哪些 / 还有什么没做 / 待办列表

### 安装

**Git Clone：**

```bash
git clone https://github.com/z-Zihan/awesome-skills.git
```

**SKILL.md 格式规范：**

```yaml
---
name: skill-name          # 唯一标识，kebab-case
version: "1.0.0"         # 语义化版本号，每次修改 skill 时手动递增
homepage: https://...     # 仓库地址（可选）
description: >            # 触发词 + 功能描述 + NOT for 边界
  ...
---

# Skill 标题

prompt 正文...
```

- `name` — 唯一标识，也是 ClawHub 的 slug
- `version` — 语义化版本号（SemVer），每次修改 skill 内容时手动递增（patch → minor → major），方便对比本地和 ClawHub 版本
- `description` — 包含触发词和 NOT for 边界，是 skill 匹配的关键字段

将 `SKILL.md` 放到你的 Agent 能扫描到的目录：

| Agent | 安装路径 | 格式兼容 |
|---|---|---|
| OpenClaw | `~/.openclaw-autoclaw/skills/<name>/` | ✅ 原生 |
| Claude Code | `~/.claude/skills/<name>/` | ✅ 原生 |
| Codex | `~/.codex/skills/<name>/` | ✅ 原生 |
| Cursor | `.cursor/rules/<name>.md` | ✅ 原生 |
| Cline | `.clinerules` | ✅ 原生 |

> 💡 五大平台均使用相同的 SKILL.md 格式（YAML frontmatter + markdown prompt），无需任何转换，直接安装即可。

**一键安装（OpenClaw 用户）：**

```bash
openclaw skills install code-review-ProMax
openclaw skills install fe-cli
openclaw skills install screenshot-to-prompt
openclaw skills install project-doc-analyst
openclaw skills install project-onboarding
openclaw skills install skill-creator-ProMax
openclaw skills install skill-review-pro
openclaw skills install dev-mentor
openclaw skills install context-budget-analyzer
openclaw skills install delivery-spec-audit
openclaw skills install rednote-creator
openclaw skills install english-assessment
openclaw skills install todo-list-promax
openclaw skills install renovation-143m
openclaw skills install git-author-guard
openclaw skills install scheduled-task-autopsy
openclaw skills install feishu-doc-export
openclaw skills install fix-dedupe
openclaw skills install arxiv-daily-scan
openclaw skills install verify-date-audit
openclaw skills install approval-safe-ops
openclaw skills install pr-ship-flow
openclaw skills update --all
```

**手动安装（Claude Code / Codex 用户）：**

```bash
# Claude Code
ln -s ~/path/to/awesome-skills/todo-list-promax ~/.claude/skills/todo-list-promax

# Codex
ln -s ~/path/to/awesome-skills/todo-list-promax ~/.codex/skills/todo-list-promax
```

安装后重启 Agent 即可生效。

### 体系职责边界 / Skill Pipeline Architecture

本项目不是零散 Skill 的集合，而是一个有职责分层的设计体系。各 Skill 严格遵循单一职责，通过协作流程串联：

```
skill-creator-ProMax（生成）
        ↓
  skill-review-pro（测评验证）
        ↓ （不合格）
  修复循环（review-pro 内置）
        ↓ （合格）
  发布就绪
```

| Skill | 职责 | NOT for |
|-------|------|---------|
| **skill-creator-ProMax** | 结构设计 + 多平台文件生成 + 测评引导 | 测试 / 评分 / 修复 |
| **skill-review-pro** | 静态审查 + 行为测试（对抗/边界/歧义）+ 评分 + 修复 | 生成 / 设计 |
| **code-review-ProMax** | 代码变更风险审查 + 直接修复模式 | Skill 质量评审 |

**架构原则**：
- **各 Skill 不越界** — creator 不内置测试，reviewer 不生成 prompt
- **模块化按需加载** — 每个 Skill 只在需要时加载相关子模块
- **Stage 流程驱动** — 显式阶段 + 暂停确认 + 回退机制，避免一次性输出
- **修复闭环** — 评审发现问题 → 用户确认 → 执行修复 → 回归验证

### 版本管理

**版本号来源**：SKILL.md frontmatter 的 `version` 字段是唯一版本来源，CI 不生成版本号。

**更新流程**：
1. 修改 SKILL.md 内容
2. 手动 bump `version` 字段
3. push main → CI 自动校验版本号（必须大于 ClawHub 最新版）→ 发布

**版本号规则**：

| 改动类型 | 版本变化 | 示例 |
|---------|---------|------|
| 小修（修 bug、补细节） | patch +1 | 2.0.0 → 2.0.1 |
| 加功能、改流程 | minor +1 | 2.0.1 → 2.1.0 |
| 大重构、不兼容变更 | major +1 | 2.1.0 → 3.0.0 |

**忘了 bump 怎么办？** CI 会拦截并报错，提示版本号未增长，补上再推即可。

**全量发布**（所有 skill 重发一遍）：推 tag 触发，如 `git tag v2.0.0 && git push origin v2.0.0`

### 贡献

1. 创建文件夹 + `SKILL.md`，包含 YAML frontmatter
2. Push 到 `main`，自动发布

**SKILL.md 编写规范**：

- **必须中英双语**：所有内容同时包含中文和英文
- **Frontmatter description**：纯中文（ClawHub 卡片展示优先中文）
- **标题**：中文在前，英文在后，用 `/` 分隔，如 `## 标题 / English Title`
- **正文**：中文在先，英文跟在后面
- **每次修改后自查**：所有标题和段落都有双语、新增章节补了英文、description 保持纯中文
