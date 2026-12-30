---
name: react-best-practices
description: "Optimize React and Next.js applications using Vercel's performance, composition, RSC, and data-fetching rules. Do not use for non-React backends."
domain: 01-software-engineering
source: https://github.com/vercel-labs/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from vercel-labs/agent-skills (https://github.com/vercel-labs/agent-skills) | License: MIT -->
# React Best Practices

> **Source**: [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## High-Impact Rule Categories
1. **Eliminate Waterfalls**: parallelize independent fetches with `Promise.all()`; move awaits into branches where data is used.
2. **Bundle Size**: import directly instead of large barrel files; dynamically import heavy client widgets.
3. **Server-Side (RSC)**: minimize serialized props across Server -> Client boundaries; use `React.cache()` for per-request deduplication.
4. **Client Re-renders**: keep state local; derive values during render instead of syncing with `useEffect`.
5. **Composition Patterns**: prefer compound components and render slots over proliferating boolean props.
6. **View Transitions**: wrap stateful route/UI updates in View Transitions carefully without breaking reduced-motion.

## Verification Gate
- Inspect bundle delta and verify no hydration warnings or cascading fetch waterfalls.
