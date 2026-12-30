# Edge, WAF & Zero Trust Reference

Load this module when reviewing Cloudflare One, API gateways, reverse proxies, bot verification, or DDoS controls.

## Cloudflare One & Zero Trust Migrations

- **Access & Gateway**: Verify default-deny Access policies, device posture checks (HIP/WARP) where required, and least-privilege Tunnel ingress rules.
- **Migration Accounting**: When migrating from Zscaler, Palo Alto, legacy VPN, or SWG, maintain a source-rule accounting table marking each rule `migrated`, `partial`, or `not-migrated` with reason, impact, and owner. Never substitute broad catch-all allow rules.
- **Rollout Safety**: Stage migrated rules disabled or in audit mode first, pilot with a test group, and confirm `cloudflared` replicas are actually running rather than assuming API tunnel creation suffices.

## Gateway HTTP Forward Workers

- Call `next(request)` at most once inside `GatewayMiddleware.handle(request, context, next)`.
- Handle `context.identity()` and `context.devicePosture()` errors explicitly; remember invocation failures fail closed.
- Account for bypasses: only the first matching Forward policy executes a Worker, HTTPS requires decryption, WebSockets bypass the Worker, and outbound `fetch()` subrequests drop Gateway egress policies.

## Turnstile Bot Verification

- Always enforce server-side `siteverify` validation (even in pre-clearance mode) checking both `TURNSTILE_SECRET` and allowed `TURNSTILE_HOSTNAMES`.
- Ensure production hostname allowlists exclude `localhost` and `127.0.0.1`.

## DDoS & Programmable Flow Protection

- Confirm rule scopes (global, region, datacenter), verify eBPF/C filter programs locally before deployment, and stage new mitigations in monitoring mode before enforcement.
