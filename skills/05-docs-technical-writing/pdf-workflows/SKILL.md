---
name: pdf-workflows
description: "Extract text/tables, merge/split, convert pages to images, OCR, and fill AcroForm or flat PDF forms accurately. Do not use for editable collaborative prose drafts."
domain: 05-docs-technical-writing
source: https://github.com/anthropics/skills/tree/main/skills/pdf
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/pdf) | License: Apache-2.0 -->
# Pdf Workflows

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pdf) &nbsp;|&nbsp; **Domain**: `05-docs-technical-writing` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Workflow
- Inspect fillable AcroForm fields first before overlaying text coordinates.
- For visual verification, render PDF pages to PNGs and check bounding boxes for overlap, truncation, or clipped margins.
- Never fabricate missing names, signatures, or dates on forms—leave blank fields or bracketed placeholders.
