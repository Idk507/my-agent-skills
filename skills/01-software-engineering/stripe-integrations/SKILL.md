---
name: stripe-integrations
description: "Implement and upgrade Stripe payments, Checkout, Billing subscriptions, and idempotent webhooks safely. Do not use for non-payment CRUD APIs."
domain: 01-software-engineering
source: https://github.com/VoltAgent/claude-code-skills
license: "MIT"
---
<!-- Attribution: Synthesized from VoltAgent/claude-code-skills (https://github.com/VoltAgent/claude-code-skills) | License: MIT -->
# Stripe Integrations

> **Source**: [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Best Practices
- Always verify webhook signatures using the raw request body and endpoint signing secret.
- Handle webhook events idempotently (store processed `event.id` values and ignore duplicates).
- Never trust client-supplied prices or plan IDs; resolve price IDs server-side.
- When upgrading Stripe API versions, check breaking schema changes in changelogs and pin `apiVersion` explicitly.
- Handle `payment_intent.payment_failed`, `invoice.payment_failed`, and subscription status transitions gracefully.

## Verification Gate
- Test webhook replay, duplicate delivery, and failed payment flows in Stripe test mode.
