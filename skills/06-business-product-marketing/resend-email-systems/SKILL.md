---
name: resend-email-systems
description: "Build reliable transactional/agent email systems with Resend API, React Email templates, batching, idempotency, webhooks, and SPF/DKIM/DMARC deliverability. Do not send unverified bulk mail."
domain: 06-business-product-marketing
source: https://github.com/resend/resend-skills
license: "MIT"
---
<!-- Attribution: Synthesized from resend/resend-skills (https://github.com/resend/resend-skills) | License: MIT -->
# Resend Email Systems

> **Source**: [resend/resend-skills](https://github.com/resend/resend-skills) &nbsp;|&nbsp; **Domain**: `06-business-product-marketing` &nbsp;|&nbsp; **License**: `MIT`

## Deliverability & Reliability Checklist
- Configure and verify SPF, DKIM, and DMARC DNS records on the sending domain.
- Use idempotency keys on retries and verify webhook signatures (`svix-*` headers).
- Build responsive, accessible email templates via React Email with plain-text fallbacks.
- Enforce unsubscribe headers (`List-Unsubscribe`), CAN-SPAM, and GDPR consent rules on non-transactional sends.
