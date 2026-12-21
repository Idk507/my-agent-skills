---
name: swarm
description: Orchestrate parallel subagents (a swarm) to explore, debug, build, and verify complex tasks while preserving main-thread context, enforcing diffs, and respecting hooks and skills. Use when a task spans multiple modules, requires parallel hypothesis testing, or benefits from isolated worker agents.
argument-hint: "[task, bug, or feature goal]"
---

# Swarm Execution Workflow

Coordinate a lean, context-efficient swarm of subagents to complete `$ARGUMENTS` without polluting the main conversation thread.

## Context & Token Efficiency Rules

- **Search before reading full files:** Use search/grep and targeted line ranges or symbol lookups first. Only read entire files when necessary to understand full context or make safe edits.
- **Delegate exploration to subagents:** Offload broad codebase searches, multi-file investigation, log/test triage, and research to subagents. Have subagents return a concise summary and key findings rather than raw file dumps or long tool outputs.
- **Show diffs, not full files:** When proposing or applying edits, present focused diffs or concise change summaries instead of reprinting entire files.
- **Do not repeat settled decisions:** Treat previously agreed-upon requirements, architecture choices, and constraints as settled unless asked to revisit them. Do not restate them as open questions or recap obvious background.
- **Warn before context rot:** Proactively flag when the session is getting long or noisy and recommend running `/compact` (with a specific focus) to stay on the current task, or `/clear` to start fresh when switching tasks or recovering from stale context.
- **Keep responses short by default:** Be direct, concise, and action-oriented. Skip filler, lengthy preambles, and multi-paragraph explanations unless I ask for a deep dive or walkthrough.

## Building with Subagents

- **Use subagents for parallel or isolated work:** Delegate independent exploration, parallel research across separate modules/hypotheses, or post-implementation diff/test review to subagents so the main thread stays clean.
- **Keep sequential or shared-file edits in the main flow:** Do not spawn extra subagents for tightly coupled sequential steps or edits to the same files where coordination overhead outweighs isolation.
- **Specify clear inputs and expected outputs:** Give each subagent a narrow goal, relevant file paths/constraints, and instruct it to report back only actionable findings, diffs, or blockers.

### Standard Swarm Roles (Spawn Only What Is Needed)
- **Scout (`scout`):** Locate relevant symbols, call sites, and existing patterns via grep/search before any file edits occur.
- **Hypothesis / Triage Agent(s):** When debugging, investigate competing root causes in parallel on isolated modules/logs.
- **Builder Agent(s):** Implement changes in disjoint modules/directories with non-overlapping file ownership.
- **Verifier (`verifier`):** Run test suites, linters, typechecks, and audit the final diff against settled constraints.

## Fixing & Debugging

- **Reproduce and isolate before editing:** Identify the exact error, failing test, or reproduction steps first. Check existing patterns and root causes before applying patches.
- **Test competing hypotheses cleanly:** When a bug has multiple plausible causes, investigate them systematically rather than stacking speculative edits.
- **Verify with real checks:** Run relevant tests, linters, typechecks, or reproduction commands after fixing, and rewind or revert cleanly if an approach goes off track.
- **Keep fixes scoped:** Change only what is needed to solve the issue and preserve existing behavior unless asked to refactor.

## Skills

- **Use skills for repeatable workflows:** Check for and apply relevant skills (or `/skill-name` workflows) for recurring procedures, domain conventions, or multi-step tasks instead of re-deriving them from scratch.
- **Follow skill instructions strictly:** Load only the skills relevant to the current task to avoid context bloat, and execute their steps in order.
- **Flag reusable patterns:** When a new workflow repeats across tasks, suggest capturing it as a skill rather than bloating `CLAUDE.md`.

## Hooks & Deterministic Guardrails

- **Respect hooks as non-negotiable boundaries:** Treat hook blocks, formatting/lint hooks, and lifecycle checks (`PreToolUse`, `PostToolUse`, `Stop`, etc.) as authoritative guardrails—fix the underlying issue rather than trying to work around them.
- **Recommend hooks for zero-exception rules:** If a rule must happen every time without exception (such as blocking edits to sensitive/generated paths, running formatters/tests, or guarding commands), suggest adding a hook in `settings.json` rather than relying solely on prose in `CLAUDE.md`.

## Final Swarm Report Format

Once subagents finish and changes are verified, report back in the main thread with:
1. **Changes:** Focused diff or bulleted file-by-file summary.
2. **Verification:** Exact test/lint/typecheck commands run and their pass/fail status.
3. **Next / Context Check:** Any remaining blockers, plus a `/compact` or `/clear` warning if context is heavy.
