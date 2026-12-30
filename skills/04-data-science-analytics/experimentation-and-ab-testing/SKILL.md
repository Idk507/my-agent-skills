---
name: experimentation-and-ab-testing
description: "Design A/B tests, compute sample size/power, check guardrails, and interpret experiment readouts without peeking bias. Do not declare significance from underpowered runs."
domain: 04-data-science-analytics
source: https://github.com/VoltAgent/claude-code-skills
license: "MIT"
---
<!-- Attribution: Synthesized from VoltAgent/claude-code-skills (https://github.com/VoltAgent/claude-code-skills) | License: MIT -->
# Experimentation And Ab Testing

> **Source**: [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) &nbsp;|&nbsp; **Domain**: `04-data-science-analytics` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Pre-register primary metric, guardrail metrics, minimum detectable effect (MDE), alpha (`0.05`), and power (`0.80`).
- Verify randomization unit and check for **Sample Ratio Mismatch (SRM)** before reading lifts.
- Avoid early peeking; report confidence intervals alongside p-values and practical business impact.
