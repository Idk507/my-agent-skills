# RALPH Iteration Prompt

1. Read `prd.json`, `progress.txt`, and `git log --oneline -10`.
2. Select the single highest-priority story with `"passes": false`.
3. Implement ONLY that story cleanly inside repository `CONSTRAINTS.md`.
4. Run deterministic verification (tests, typecheck, linter). If UI story, verify via Playwright.
5. If green: commit, mark `"passes": true` in `prd.json`, append concise learnings to `progress.txt`.
6. When ALL stories pass, emit `EXIT_SIGNAL: true` and `<promise>COMPLETE</promise>`.
