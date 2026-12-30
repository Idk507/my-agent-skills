---
name: core-web-vitals
description: "Diagnose and fix Largest Contentful Paint (LCP), Interaction to Next Paint (INP), and Cumulative Layout Shift (CLS). Do not use for CLI/batch pipelines."
domain: 01-software-engineering
source: https://github.com/addyosmani/web-quality-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/web-quality-skills (https://github.com/addyosmani/web-quality-skills) | License: MIT -->
# Core Web Vitals

> **Source**: [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Target Thresholds
| Metric | Good | Needs Improvement | Poor | Primary Fixes |
|---|---|---|---|---|
| **LCP** | `<= 2.5s` | `2.5s - 4.0s` | `> 4.0s` | Preload hero image, `fetchpriority="high"`, inline critical CSS, eliminate render-blocking JS, optimize TTFB |
| **INP** | `<= 200ms` | `200ms - 500ms` | `> 500ms` | Break up long tasks (>50ms), defer non-critical work, reduce DOM size, optimize event handlers |
| **CLS** | `<= 0.1` | `0.1 - 0.25` | `> 0.25` | Reserve explicit `width`/`height` or `aspect-ratio` on media/embeds, `font-display: swap` + fallback metrics, avoid inserting DOM above fold |

## Guardrail
- Target Lighthouse Performance **>= 90**. Separate **measured** CrUX/RUM/DevTools trace data from **source-code hypotheses**.
