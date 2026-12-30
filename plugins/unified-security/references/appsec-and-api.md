# Application & API Security Reference

Load this module when reviewing web applications, backends, APIs, microservices, or mobile clients.

## High-Priority Boundary Checks

- **Identity & Access Control**: Verify authentication on every non-public route; enforce object-level authorization (IDOR/BOLA) and tenant isolation on reads, updates, deletes, and bulk actions.
- **Session, Token & OAuth/SAML Lifecycle**: Check JWT algorithm pinning, signature/issuer/audience checks, token revocation, CSRF protection on state-changing cookie flows, and cache-key isolation on authz caches.
- **Input Handling & Injection**: Parameterized queries for SQL/NoSQL; context-aware encoding for HTML/JS/CSS; safe argument arrays (no shell string interpolation); strict path normalization against traversal; XML external entity disabling.
- **SSRF & Egress Control**: Allowlist outbound schemes/hosts; resolve DNS and block link-local, loopback, and cloud metadata IPs before connecting; re-check after redirects.
- **Business Logic & Webhooks**: Verify webhook HMAC signatures on raw bodies before parsing; enforce idempotency and atomic state transitions for payments, credits, and approvals.
- **File Uploads**: Enforce size limits, content/extension allowlists, randomized storage keys, quarantined scanning, and non-executable serving headers.
- **Secret Serialization & Logging**: Check serializers (`JSON.stringify`, `model_dump`, `asdict`, `repr`), error handlers, traces, and logs for leaked tokens, cookies, API keys, or PII.
