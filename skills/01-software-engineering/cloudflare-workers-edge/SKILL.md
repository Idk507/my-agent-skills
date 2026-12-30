---
name: cloudflare-workers-edge
description: "Build, profile, and deploy Cloudflare Workers, Durable Objects, Agents SDK, Turnstile, and Next.js on Cloudflare with wrangler/cf-cli. Do not use for AWS-only stacks."
domain: 01-software-engineering
source: https://github.com/cloudflare/skills
license: "MIT"
---
<!-- Attribution: Synthesized from cloudflare/skills (https://github.com/cloudflare/skills) | License: MIT -->
# Cloudflare Workers Edge

> **Source**: [cloudflare/skills](https://github.com/cloudflare/skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Key Mechanics
- Configure `wrangler.toml` / `wrangler.jsonc` with explicit `compatibility_date` and minimal bindings.
- **Durable Objects**: use SQLite-backed storage where appropriate, avoid hot single-key bottlenecks, keep alarm handlers idempotent.
- **Agents SDK**: route stateful WebSocket/HTTP agents cleanly; isolate per-tenant state; configure MCP OAuth secrets via `wrangler secret put`.
- **Profiling & Email**: use `workers-profiling` for CPU spikes; verify SPF/DKIM/DMARC for Cloudflare Email Service.
- **Migrations**: handle Cloudflare One / Gateway rules incrementally with canary verification.

## Verification Gate
- `wrangler deploy --dry-run` succeeds with zero missing bindings or secret leaks.
