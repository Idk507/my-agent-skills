---
name: cfo-review
description: "Execute a 6-question executive financial review returning a GREEN / YELLOW / RED verdict with decision triggers. Do not fabricate financial inputs."
domain: 06-business-product-marketing
source: https://github.com/alirezarezvani/claude-skills/blob/main/c-level-agents/skills/cfo-review/SKILL.md
license: "MIT"
---
<!-- Attribution: Synthesized from alirezarezvani/claude-skills (https://github.com/alirezarezvani/claude-skills/blob/main/c-level-agents/skills/cfo-review/SKILL.md) | License: MIT -->
# Cfo Review

> **Source**: [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/blob/main/c-level-agents/skills/cfo-review/SKILL.md) &nbsp;|&nbsp; **Domain**: `06-business-product-marketing` &nbsp;|&nbsp; **License**: `MIT`

## 6 Forcing Questions
1. **Burn Multiple**: How efficiently does this spend create durable ARR/value?
2. **LTV / CAC**: What are the verified unit economics and payback window?
3. **Dilution / Capital Efficiency**: How does this affect runway and capital requirements?
4. **Alternatives**: What lower-cost or higher-ROI alternative exists?
5. **Gross Margin**: Does this expand, hold, or compress gross margin?
6. **Bear-Case Survival**: Does the company survive if growth misses plan by 50%?

## Verdict Output
Emit `GREEN` (approve), `YELLOW` (conditional with milestones), or `RED` (reject/rework) with explicit reversal triggers.
