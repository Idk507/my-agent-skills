---
name: api-and-interface-design
description: "Design contract-first REST/GraphQL/RPC APIs applying Hyrum's Law, One-Version Rule, boundary validation, and clean error semantics. Do not use for CSS-only changes."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Api And Interface Design

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Define request/response schemas explicitly (OpenAPI 3.1, Zod, or Pydantic) before writing handlers.
- Apply **Hyrum's Law**: assume callers depend on every observable behavior (ordering, error codes, null vs omitted fields).
- Apply **One-Version Rule** internally; version external breaking changes explicitly.
- Standardize error envelopes (code, message, field details, correlation/request ID) with correct HTTP statuses.
- Implement idempotency keys for non-idempotent mutations (payments, job triggers, webhooks).
- Validate inputs strictly at system boundaries; never leak stack traces or internal IDs.

## Verification Gate
- Schema validates cleanly and error-path tests cover 400, 401/403, 404, 409, 429, and 500 semantics.
