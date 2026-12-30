---
name: remember
description: "Save a durable project fact, decision or correction to .claude/memory so later sessions load it. Use when the user says remember, note or from now on, or after they correct an approach."
---

# Remember

Memory lives in `.claude/memory/` in the project: `INDEX.md` (loaded at every session start) plus one file per topic.

1. Check `INDEX.md` for an existing entry and update it rather than duplicating.
2. Save only what the code and git history do not already say: decisions and why, constraints, corrections, gotchas.
3. Never store secrets, tokens or personal data.
4. Write `.claude/memory/<slug>.md` with the fact, **why**, **how to apply**, and the date.
5. Add one line to `INDEX.md`: `- [Title](slug.md): hook`. Keep the index under 100 lines.
