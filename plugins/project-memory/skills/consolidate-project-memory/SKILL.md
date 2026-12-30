---
name: consolidate-project-memory
description: "Prune and merge project memory: remove duplicates and stale facts and keep the index small. Use when the index grows past about 100 lines or entries contradict each other."
---

# Consolidate Project Memory

1. Read every file in `.claude/memory/`.
2. Merge duplicates; where two conflict, check the code and keep the true one.
3. Delete entries the repo now records itself. List what you will delete and get a yes first.
4. Rebuild `INDEX.md`, one line per file.
