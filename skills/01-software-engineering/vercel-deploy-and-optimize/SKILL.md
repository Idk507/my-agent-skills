---
name: vercel-deploy-and-optimize
description: "Deploy, configure env vars, debug build status, and optimize Next.js/AI SDK apps on Vercel. Do not use for Cloudflare-only deploys."
domain: 01-software-engineering
source: https://github.com/vercel/vercel-plugin
license: "MIT"
---
<!-- Attribution: Synthesized from vercel/vercel-plugin (https://github.com/vercel/vercel-plugin) | License: MIT -->
# Vercel Deploy And Optimize

> **Source**: [vercel/vercel-plugin](https://github.com/vercel/vercel-plugin) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
- Inspect project root for `vercel.json`, `next.config.*`, and linked `.vercel/` project settings.
- Use scoped env var separation (Development / Preview / Production); never commit tokens.
- Prefer Incremental Static Regeneration / cache components where data freshness allows.
- Keep `vercel-plugin` hooks lightweight (session-start detection + observer-only post-tool default).

## Verification Gate
- Build passes locally with zero TypeScript errors and preview deployment returns HTTP 200 on core routes.
