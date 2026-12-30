---
name: ralph-loop
description: Start a bounded RALPH loop with mandatory --max-iterations cap and session isolation.
user-invocable-only: true
---
Invoke `ralph-autonomous-loop`. Confirm `prd.json` stories are small enough for one context window, set `--max-iterations` explicitly (default 10), write `session_id` into `.claude/ralph-loop.local.md`, and run with `ralph_stop_hook.py`.
