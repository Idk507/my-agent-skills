---
name: web-quality-audit
description: "Orchestrate full web quality audit across Core Web Vitals, accessibility, SEO, browser best practices, and agentic browsing readiness. Do not use for non-web CLIs."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/web-quality-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/web-quality-skills (https://github.com/addyosmani/web-quality-skills) | License: MIT -->
# Web Quality Audit

> **Source**: [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Audit Matrix
1. **Performance & CWV**: LCP `<= 2.5s`, INP `<= 200ms`, CLS `<= 0.1`, Perf score `>= 90`.
2. **Accessibility**: WCAG 2.1 AA (Perceivable, Operable, Understandable, Robust); target `100` automated + manual keyboard/screen-reader check.
3. **SEO**: crawlability, indexability, heading hierarchy, structured JSON-LD; target `>= 95`.
4. **Best Practices**: HTTPS, security headers, zero console errors, modern APIs; target `>= 95`.
5. **Agentic Browsing**: clean semantic HTML, optional `llms.txt` / WebMCP readiness.
