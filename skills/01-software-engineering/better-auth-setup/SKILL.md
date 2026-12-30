---
name: better-auth-setup
description: "Configure Better Auth providers, email/password, organizations, 2FA, session policies, and error diagnostics. Do not use for anonymous public sites."
domain: 01-software-engineering
source: https://github.com/VoltAgent/claude-code-skills
license: "MIT"
---
<!-- Attribution: Synthesized from VoltAgent/claude-code-skills (https://github.com/VoltAgent/claude-code-skills) | License: MIT -->
# Better Auth Setup

> **Source**: [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
- Configure auth server instance with explicit secret from environment (`BETTER_AUTH_SECRET`) and trusted origins.
- Add only required plugins: `emailAndPassword`, OAuth `providers`, `organization`, `twoFactor`.
- Enforce CSRF protection, secure HTTP-only cookies, and strict password/rate-limit rules.
- Map error codes using `explain-error` patterns without exposing whether an email exists during login/reset.

## Verification Gate
- Verify sign-up, sign-in, session expiry, 2FA challenge, and unauthorized route protection.
