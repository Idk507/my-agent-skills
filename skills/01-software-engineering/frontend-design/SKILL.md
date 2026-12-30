---
name: frontend-design
description: "Create distinctive, production-grade frontend interfaces avoiding generic AI defaults via intentional typography, color palettes, spacing, and motion. Do not use for backend-only APIs."
domain: 01-software-engineering
source: https://github.com/anthropics/skills/tree/main/skills/frontend-design
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/frontend-design) | License: Apache-2.0 -->
# Frontend Design

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Design Principles
1. **Commit to a clear aesthetic direction** tailored to the domain before writing CSS/JSX.
2. **Typography**: pair expressive display/heading type with crisp, readable body text (`>= 15–16px` web floor, generous line height).
3. **Color & contrast**: 2–3 intentional hues + neutral surfaces; enforce WCAG >= 4.5:1 text contrast.
4. **Spatial hierarchy**: keep macro whitespace between sections visibly larger than micro padding inside cards.
5. **Motion**: purposeful micro-interactions respecting `prefers-reduced-motion`.
6. **Anti-slop check**: avoid default purple-on-white gradients, cookie-cutter card grids, and unaligned baselines.

## Verification Gate
- Check responsive breakpoints (mobile, tablet, desktop) and contrast ratios before finalizing.
