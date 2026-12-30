---
name: token-audit
description: Inspect session token waste, repeated tool calls, unused MCP tools, and recommend pruning.
user-invocable-only: true
---
Invoke `token-economizer`. Review `~/.claude/loop-breaker/state/` and `.claude/hooks/logs/`, identify unused MCP/plugin tools to mask, and recommend compression layers (`rtk`, `context-mode`, or `headroom`) matching observed bottlenecks.
