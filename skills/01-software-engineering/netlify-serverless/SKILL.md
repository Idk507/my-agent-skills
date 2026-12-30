---
name: netlify-serverless
description: "Configure Netlify Functions, Edge Functions, Blobs, DB, Image CDN, Forms, Caching, and AI Gateway. Do not use for Kubernetes manifests."
domain: 01-software-engineering
source: https://github.com/VoltAgent/claude-code-skills
license: "MIT"
---
<!-- Attribution: Synthesized from VoltAgent/claude-code-skills (https://github.com/VoltAgent/claude-code-skills) | License: MIT -->
# Netlify Serverless

> **Source**: [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Coverage
- **Functions & Edge**: choose Edge Functions for low-latency middleware/geo-routing; standard Functions for Node APIs/heavy compute.
- **Storage & DB**: Netlify Blobs for KV/object data; Netlify DB for branching Postgres tied to deploy previews.
- **Media & Caching**: Netlify Image CDN for on-the-fly transforms; explicit `Cache-Control` / `Netlify-CDN-Cache-Control` headers.
- **AI Gateway**: route LLM calls via Netlify AI Gateway to avoid hardcoded provider keys in client code.

## Verification Gate
- Validate `netlify.toml` redirects, headers, and build command with local preview before deploying.
