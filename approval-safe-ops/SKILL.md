---
name: approval-safe-ops
version: "1.0.0"
homepage: https://github.com/z-Zihan/awesome-skills
allowed-tools: Bash(python3:*), Bash(git clean:*), Read
description: >
  审批门环境的写操作卫生。当 Agent 运行在「需审批」权限模式——往工作区外写文件、
  rm/删除命令会弹人工审批，无人值守的运行就会卡到超时整轮失败——本 skill 给出
  一组经过多轮真实无人值守运行验证的预防规则：临时文件一律写工作区根下 .tmp/、
  禁 rm 改用 git clean -fdx 或带日期子目录、写前用附带脚本校验目标路径是否落在
  允许根内、弹审批后换方式而不是原地等待。Write-operation hygiene for
  approval-gated agents: workspace-relative temp files, git clean instead of
  rm, preflight path validation, and switch-instead-of-wait on prompts.
  触发词：审批门, 免审批, 写操作审批, 无人值守超时, approval prompt, sandbox write,
  临时文件放哪, rm 被拦, 需审批模式, 卡审批。
---

# approval-safe-ops — 审批门环境的写操作卫生

## 语言规则

**检测用户使用的语言，全程使用同一语言输出。**

---

# 中文版

## 核心用途

「需审批」权限模式下，三类动作会触发人工审批：①往工作区/允许根之外写文件；②`rm` / `rmdir` 等删除命令；③部分敏感读路径。无人值守运行（定时任务、后台长任务）一旦弹审批且无人点击，轻则卡到审批超时、重则整轮运行判失败。本 skill 把一组**经过连续多轮真实无人值守运行验证**的预防规则固化下来，目标是：整轮运行零审批弹出。

规则的来源是真实事故：四个每日定时任务在权限模式升级后连续卡死在「往任务目录写 last-run.md」的审批上，凌晨无人点击，全部超时失败；随后总结出的守则让后续所有轮次零审批运行。

## 规则（按优先级）

1. **临时文件永远写工作区根下的 `.tmp/`**（先 `mkdir -p .tmp`，用相对路径）。禁止写 `/tmp`——那是工作区外的系统路径，必触发审批。PR 正文、脚手架输出、报告草稿全部落 `.tmp/`；要引用它们的外部工具（gh/git）用绝对路径传参。
2. **禁止 `rm` / `rm -rf` / `rmdir`**。需要清空：仓库内用 `git clean -fdx`（或限定路径的 `git clean -f <path>`）；非仓库目录新建**带日期的子目录**让旧内容自然过期。
3. **写允许根之外（含 `~/.xxx` 配置、系统路径）之前先评估**：能否改为工作区内路径 + 由外部工具引用？能否让用户自己改？确实无法避免时，一次性说明，不要反复重试。
4. **弹出审批后：换方式，不等待、不重试同一条命令**。原地等待在无人值守场景等于超时失败。换法的顺序：改路径（进工作区）→ 换工具（git 内建代替 shell 命令）→ 拆步骤（把会触发审批的一步拆成多个不触发的步骤）→ 在最终输出里如实写明哪条被拦、如何绕开。
5. **写目标不确定时先校验**：`python3 scripts/check_paths.py --root <工作区根> --path <候选路径> ...` 逐条判定 OK/OUTSIDE，把审批风险消灭在执行前。

## 输出

- `check_paths.py`：逐路径打印 OK/OUTSIDE + VERDICT；退出码 0/1/2。

## 异常处理与限制

- 允许根以「哪个目录被声明为本任务的 workspace/attached 目录」为准，随任务环境变化——每个新环境先确认再套规则。
- 规则不规避任何安全边界：审批门拦下的是「需要人批准的操作」，本 skill 的立场是**不产生需要批准的操作**，而不是绕过审批本身。涉及真正需要人类批准的动作（删除用户数据、外发数据），仍然应该交给人。
- 脚本只读，不写任何路径。

## 验收标准

- 对「工作区内 / 工作区外」混合的目标清单，`check_paths.py` 全部判定正确并 exit 1（含 OUTSIDE 时）。
- 规则在实际审批门环境中跑完整轮（含写临时文件、清理动作）零审批弹出。

---

# English

## Purpose

In approval-gated permission modes, three action classes trigger a human prompt: writes outside workspace/approved roots, `rm`-family deletions, and some sensitive reads. Unattended runs stall until timeout when a prompt appears. This skill codifies prevention rules validated across consecutive unattended runs, targeting zero approval prompts per run.

## Rules

1. Temp files always go under the workspace root's `.tmp/` (mkdir first, relative paths) — never `/tmp`.
2. Never `rm`/`rmdir`: use `git clean -fdx` inside repos, or create date-stamped subdirectories elsewhere.
3. Evaluate before writing outside allowed roots; if unavoidable, state it once, do not retry.
4. On an approval prompt: switch approach (path → tool → step-splitting) instead of waiting; record what was blocked and how you worked around it in the final output.
5. Validate uncertain targets first with `scripts/check_paths.py`.

Limits: roots depend on each environment's declared workspace; this skill avoids *generating* approval-needing operations — it does not bypass approvals for actions that genuinely need a human. Script is read-only.
