---
name: data-pipeline-and-sql-tuning
description: "Build idempotent ETL/ELT pipelines with incremental loads, schema checks, dead-letter handling, and query optimization. Do not skip backfill safety."
domain: 04-data-science-analytics
source: https://github.com/Samarth0211/claude-skills-free
license: "MIT"
---
<!-- Attribution: Synthesized from Samarth0211/claude-skills-free (https://github.com/Samarth0211/claude-skills-free) | License: MIT -->
# Data Pipeline And Sql Tuning

> **Source**: [Samarth0211/claude-skills-free](https://github.com/Samarth0211/claude-skills-free) &nbsp;|&nbsp; **Domain**: `04-data-science-analytics` &nbsp;|&nbsp; **License**: `MIT`

## Standards
- Make pipeline runs idempotent (safe to re-run on retries without duplicating rows).
- Enforce data quality gates (row count bounds, null thresholds, uniqueness, freshness SLA).
- Separate raw/staging/mart layers cleanly; track lineage and schema drift alerts.
