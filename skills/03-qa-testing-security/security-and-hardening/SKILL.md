---
name: security-and-hardening
description: "Audit and harden applications against OWASP Top 10:2025, broken auth/authz, secrets exposure, and supply-chain risks. Do not use for unrelated prose tasks."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Security And Hardening

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Priority Checks
- **Access control**: verify server-side authorization on every mutation/read (prevent IDOR/BOLA).
- **Injection**: parameterized SQL, safe subprocess calls, output encoding.
- **Auth & Sessions**: secure cookies, CSRF, MFA/2FA support, rate limiting.
- **Secrets & Deps**: scan for hardcoded credentials, check lockfile vulnerabilities, pin CI actions.
- **Headers**: CSP, HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy`.
