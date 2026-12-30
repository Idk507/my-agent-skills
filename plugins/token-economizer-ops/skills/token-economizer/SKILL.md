---
name: token-economizer
description: "Use when diagnosing bloated token usage, unwanted tool calls, repetitive retry loops, or configuring Microsoft TokenEconomizer / TokenOps cost controls. Do not disable safety checks to save tokens."
domain: 02-ai-engineering
source: https://github.com/microsoft/TokenEconomizer
license: "MIT"
---
<!-- Attribution: Synthesized from microsoft/TokenEconomizer (arXiv:2610.22732, 18.4-30.9% mean cost savings on SWE-Bench), sakshya73/loop-breaker, and phuryn/burnstop -->
# Token Economizer & Tool-Call Control

## 3 Experience-Driven Mechanisms (`microsoft/TokenEconomizer`)
1. **Micro-Skill Injection**: distill recurring repo facts into concise one-line hints with cheap detectors; inject at session start only after `n >= 3` non-overlapping sessions confirm need rate (`rho >= 0.4`), decay `gamma = 0.8`, contradiction penalty `lambda = 5`.
2. **Dynamic Tool Pruning**: protect core tools (`shell`, `read`, `write`, `edit`); mask unused MCP/plugin tools after `k = 3` consecutive unused tasks (or `p = 10` prompts across sessions); re-audit every `R = 5` tasks.
3. **Failure-Loop Intervention**: compute learned turn budget `B_i = 1.25 * Q_90`, watch for error/churn repeats after each tool call, inject `<= 1` focused redirect per turn (avoid killing honest progress).

## Layered Defense Stack
- **PreToolUse (`hooks/scripts/loop_breaker_hook.py`)**: blocks consecutive repeats (`threshold=5`), structural retry storms, short cycles (read-only exempt), and optional `max_tool_calls`. **Fails open on internal errors** (`openai/codex#41271` protection).
- **Stop (`hooks/scripts/burnstop_hook.py`)**: tracks per-session step/budget ceilings; honors `stop_hook_active: true`; exempts reset commands.
- **Output Compression**: pair with `rtk-ai/rtk` (CLI shell output filter, <25 ms), `mksglu/context-mode` (SQLite FTS5 sandbox keeping large tool replies out of context), or `headroomlabs-ai/headroom` (`SmartCrusher` for JSON/logs).

## Compression Tool Selection Matrix
| Tool | Best For | Measured / Reported Impact | Caveat |
|---|---|---|---|
| `microsoft/TokenEconomizer` | Cross-session repo learning, tool pruning, loop redirect | 18.4–30.9% lower mean cost (SWE-Bench) | Needs local `~/.tokeneconomizer` state |
| `rtk-ai/rtk` | Bash dev command outputs (tests, git diff, logs) | 60–90% smaller shell output | Check license (`rtk-oss` Apache-2.0 vs BUSL-1.1 engine) |
| `mksglu/context-mode` | Huge >=10 KB tool/MCP outputs | 99.4% smaller median reply (FTS5 index) | Source-available license |
| `headroomlabs-ai/headroom` | Repeated JSON arrays, logs, code proxy | 21–57% fewer input tokens (60–95% JSON) | Adds local proxy/MCP layer |
| `JuliusBrussee/caveman` | Terse responses + `trim-2` old-output folding | 33–43% cheaper tasks w/ proxy | Rules add ~1,160 input tokens; skip on per-request billing |
| `microsoft/LLMLingua` | Offline prompt / RAG / KV-cache compression | Up to 20x compression | Verify no loss on exact code/IDs |
