---
name: recall
description: "Look up earlier project decisions and notes before re-deciding something. Use when the user asks what was decided, why, or where we left off."
---

# Recall

1. Read `.claude/memory/INDEX.md`, then only the files whose line matches the question.
2. Check `.claude/memory/handoff.md` for in-flight work.
3. Verify anything that names a file, flag or function; memory can be stale. Say when it is, and fix the entry.
4. If nothing is recorded, say so and search `git log` instead of guessing.
