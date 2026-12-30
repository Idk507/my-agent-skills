---
name: docx-workflows
description: "Create, edit, redline (tracked changes/comments), validate OOXML, and visually inspect Microsoft Word (.docx) documents. Do not use for plain Markdown notes."
domain: 05-docs-technical-writing
source: https://github.com/anthropics/skills/tree/main/skills/docx
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/docx) | License: Apache-2.0 -->
# Docx Workflows

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/docx) &nbsp;|&nbsp; **Domain**: `05-docs-technical-writing` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Standards
- Use proper heading styles (`Heading 1`..`Heading 3`), consistent 10.5–11pt body floor, explicit cell padding on tables, and clean page breaks.
- When editing existing contracts/docs, preserve tracked changes (`w:ins`/`w:del`) and comments unless asked for a clean accepted copy.
- Validate OOXML schema and convert to PDF/images via LibreOffice (`HOME=/tmp`) to visually verify layout before delivery.
