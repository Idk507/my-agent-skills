---
name: egm-review
description: Run the 3-pass Goldfish Protocol in fresh isolated subagents on a design draft.
user-invocable-only: true
---
Verify isolated subagent support first (halt if unavailable). Launch `egm-comprehension-checker`, `egm-antagonistic-reviewer`, and `egm-readiness-reviewer` in parallel against the supplied design doc.
