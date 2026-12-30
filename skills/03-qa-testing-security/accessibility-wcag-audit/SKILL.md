---
name: accessibility-wcag-audit
description: "Audit and remediate WCAG 2.1 AA accessibility across semantic structure, contrast, keyboard focus, ARIA, and forms. Do not use for backend SQL migrations."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/web-quality-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/web-quality-skills (https://github.com/addyosmani/web-quality-skills) | License: MIT -->
# Accessibility Wcag Audit

> **Source**: [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## POUR Checklist
- **Perceivable**: alt text on meaningful images, `>= 4.5:1` text contrast (`3:1` large text/UI), captions/transcripts.
- **Operable**: full keyboard reachability, visible focus rings, no keyboard traps, skip-to-content link.
- **Understandable**: clear form labels, inline error recovery messages, predictable navigation, `lang` attribute.
- **Robust**: valid semantic markup, proper ARIA roles/states (`aria-expanded`, `aria-live`).
