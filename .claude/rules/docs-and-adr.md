---
paths:
  - "**/*.md"
  - "docs/**"
  - "**/adr/**"
---
# Rule: Documentation & Drift Control

<!-- Sources: https://github.com/addyosmani/agent-skills | https://github.com/vercel-labs/agent-skills -->

- Compare last-modified commit dates of referenced code vs. documentation when auditing docs; flag stale guides explicitly.
- Append entries to `CHANGELOG.md` rather than rewriting historical releases.
- Use active voice, concrete thresholds, and verifiable file paths/commands; avoid marketing filler.
- Every curated external pattern must carry an attribution link to its upstream source URL.
