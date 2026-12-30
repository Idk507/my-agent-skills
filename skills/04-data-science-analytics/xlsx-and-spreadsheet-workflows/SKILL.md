---
name: xlsx-and-spreadsheet-workflows
description: "Read, clean, analyze, format, and build Excel (.xlsx), CSV, and TSV workbooks with verified dynamic formulas and charts. Do not use for PDF brochures."
domain: 04-data-science-analytics
source: https://github.com/anthropics/skills/tree/main/skills/xlsx
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/xlsx) | License: Apache-2.0 -->
# Xlsx And Spreadsheet Workflows

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/xlsx) &nbsp;|&nbsp; **Domain**: `04-data-science-analytics` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Standards
- Use live Excel formulas (`SUM`, `SUMIFS`, `INDEX/MATCH`, `AVERAGE`) instead of hardcoded calculated values.
- Keep data tidy (one header row, consistent types, explicit currency/percent number formats).
- Verify formula evaluation via LibreOffice headless conversion when shipping `.xlsx` deliverables.
- Document data-cleaning rules and dropped/imputed rows explicitly.
