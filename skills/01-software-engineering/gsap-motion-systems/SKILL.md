---
name: gsap-motion-systems
description: "Build smooth, accessible GSAP animations using gsap-core, ScrollTrigger, and @gsap/react cleanup hooks. Do not use for static PDFs."
domain: 01-software-engineering
source: https://github.com/heilcheng/awesome-agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from heilcheng/awesome-agent-skills (https://github.com/heilcheng/awesome-agent-skills) | License: MIT -->
# Gsap Motion Systems

> **Source**: [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Guidelines
- Use `useGSAP()` from `@gsap/react` with a container `scope` ref so animations revert cleanly on unmount/StrictMode.
- Animate GPU-composited properties (`transform`, `opacity`) over layout properties (`top`, `left`, `width`).
- Wrap scroll-linked timelines with `gsap.matchMedia()` to respect `prefers-reduced-motion: reduce`.
