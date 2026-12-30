---
name: duckdb-analytics
description: "Attach databases, query Parquet/CSV/JSON files, inspect schemas, and run fast local analytics with DuckDB. Do not use for OLTP row-level web APIs."
domain: 04-data-science-analytics
source: https://github.com/duckdb/duckdb-skills
license: "MIT"
---
<!-- Attribution: Synthesized from duckdb/duckdb-skills (https://github.com/duckdb/duckdb-skills) | License: MIT -->
# Duckdb Analytics

> **Source**: [duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) &nbsp;|&nbsp; **Domain**: `04-data-science-analytics` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
- Inspect file schema and row counts first (`DESCRIBE`, `SUMMARIZE`, `COUNT(*)`) before running expensive aggregations.
- Persist reusable session attachments/views cleanly (`state.sql` convention from `duckdb/duckdb-skills`).
- Prefer projection pushdown and Parquet over loading full raw CSVs into Python memory.
- Cross-check join cardinality to catch silent fan-out / duplicate rows.

## Verification Gate
- Show exact SQL query, row counts before/after joins, and null-rate check on key columns.
