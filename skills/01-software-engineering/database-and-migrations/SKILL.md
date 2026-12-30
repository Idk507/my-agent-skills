---
name: database-and-migrations
description: "Optimize SQL schemas, indexing, query plans (EXPLAIN ANALYZE), and zero-downtime database migrations."
metadata:
  source: "https://github.com/VoltAgent/claude-code-skills"
---

# Database and Migrations

Optimize SQL schemas, indexing, query plans (EXPLAIN ANALYZE), and zero-downtime database migrations.

## Workflow
1. Run EXPLAIN ANALYZE on critical queries before adding or changing indexes.
2. Write expand-and-contract migrations with tested forward and rollback scripts.

## Guidelines
- Avoid table-locking DDL operations on large production tables.
