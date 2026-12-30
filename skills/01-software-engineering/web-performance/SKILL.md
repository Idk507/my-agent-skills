---
name: web-performance
description: "Optimize loading and runtime web performance across critical rendering path, bundling, images, fonts, caching, and server response. Do not use for pure copywriting."
domain: 01-software-engineering
source: https://github.com/addyosmani/web-quality-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/web-quality-skills (https://github.com/addyosmani/web-quality-skills) | License: MIT -->
# Web Performance

> **Source**: [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Audit Order
1. Measure first with CrUX, first-party RUM, or DevTools performance trace (`performance_start_trace`).
2. Check critical rendering path: render-blocking CSS/JS, third-party scripts, excessive preconnects.
3. Optimize media: AVIF/WebP, responsive `srcset`/`sizes`, lazy-load below the fold only (never hero LCP).
4. Optimize fonts: self-host WOFF2, subset glyphs, preload primary face.
5. Tune caching headers (`Cache-Control: immutable` on hashed assets) and compression (Brotli).

## Verification Gate
- Provide before/after trace metrics or clearly flag unmeasured items as hypotheses.
