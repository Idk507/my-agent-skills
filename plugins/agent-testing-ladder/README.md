# agent-testing-ladder

A portable Claude Code plugin implementing Addy Osmani's **6-level testing ladder** for coding agents, complete with deterministic `PreToolUse` test-immutability hooks and reference guides.

## What's Inside

```text
agent-testing-ladder/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── agent-testing-ladder/
│       ├── SKILL.md
│       └── references/
│           ├── test-ladder.md
│           └── anti-rationalization.md
├── hooks/
│   ├── hooks.json
│   └── guard-test-edits.sh
└── README.md
```

## Installation

1. Extract this folder into your Claude Code plugins directory (or add it via your local marketplace/plugin config).
2. Ensure `hooks/guard-test-edits.sh` is executable (`chmod +x hooks/guard-test-edits.sh`). On Windows, ensure Git Bash is available for hook execution.
3. Instruct Claude Code to use the `agent-testing-ladder` skill whenever implementing features, fixing bugs, or running verification.

## Test Immutability Override

The `PreToolUse` hook blocks unapproved edits to existing test files (`tests/`, `__tests__/`, `*.test.*`, `*.spec.*`, `test_*.py`). To allow an intentional contract/spec update after explicit user approval, export:

```bash
export ALLOW_TEST_MUTATION=1
```
