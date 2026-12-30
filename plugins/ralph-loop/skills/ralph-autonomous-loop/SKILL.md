---
name: ralph-autonomous-loop
description: "Use when running bounded autonomous multi-iteration coding loops (RALPH / Ralph Wiggum Loop) using prd.json, progress.txt, circuit breaker, and Stop hook verification. Do not run without --max-iterations."
domain: 02-ai-engineering
source: https://github.com/frankbria/ralph-claude-code
license: "MIT"
---
<!-- Attribution: Synthesized from snarktank/ralph, frankbria/ralph-claude-code, and anthropics/claude-plugins-official (ralph-loop) -->
# RALPH Autonomous Loop (Hardened v2)

## Core Architecture
1. **Fresh Context per Iteration** (`snarktank/ralph`): persistent memory lives ONLY in `git log`, `prd.json`, `progress.txt`, and `AGENTS.md` / `CLAUDE.md`.
2. **One Small Story per Pass**: pick the highest-priority story with `passes: false`; implement, run typecheck/tests, commit if green, set `passes: true`, append learnings to `progress.txt`.
3. **Dual-Condition Exit Gate** (`frankbria/ralph-claude-code`): stop cleanly ONLY when `completion_indicators >= 2` AND `EXIT_SIGNAL: true` (or all `prd.json` stories pass).
4. **3-State Circuit Breaker** (`CLOSED -> HALF_OPEN -> OPEN`):
   - `CB_NO_PROGRESS_THRESHOLD = 3` (no file changes)
   - `CB_SAME_ERROR_THRESHOLD = 5` (repeated identical error)
   - `CB_OUTPUT_DECLINE_THRESHOLD = 70%`
   - `CB_PERMISSION_DENIAL_THRESHOLD = 2`

## Production Safety Hardening
- **Always** set `--max-iterations` (never run unbounded `--completion-promise` alone).
- **Always** check `stop_hook_active: true` inside Stop hooks (fixes `anthropics/claude-plugins-official#5312`).
- **Always** bind `session_id` in `.claude/ralph-loop.local.md` (prevents cross-session hijacking per `anthropics/claude-code#38686`).
- **Never** `source` `.ralphrc` — parse as strict `KEY=VALUE` data only (`frankbria/ralph-claude-code#346`).
- Validate integers with `^[0-9]{1,18}$` before bash arithmetic (`#371`).
