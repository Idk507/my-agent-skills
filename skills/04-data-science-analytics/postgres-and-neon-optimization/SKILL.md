---
name: postgres-and-neon-optimization
description: "Optimize PostgreSQL and serverless Neon schemas, indexes, EXPLAIN plans, connection pooling, and egress usage. Do not use for static Markdown docs."
domain: 04-data-science-analytics
source: https://github.com/VoltAgent/claude-code-skills
license: "MIT"
---
<!-- Attribution: Synthesized from VoltAgent/claude-code-skills (https://github.com/VoltAgent/claude-code-skills) | License: MIT -->
# Postgres And Neon Optimization

> **Source**: [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) &nbsp;|&nbsp; **Domain**: `04-data-science-analytics` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Inspect `EXPLAIN (ANALYZE, BUFFERS)` before recommending or adding indexes.
- On Neon serverless Postgres, use pooled connections for short-lived functions and watch egress/compute auto-suspend patterns.
- Avoid `SELECT *` in hot paths; paginate with keyset/cursor pagination rather than large `OFFSET`.
- Check for missing foreign-key indexes, lock contention on migrations, and bloated tables.
