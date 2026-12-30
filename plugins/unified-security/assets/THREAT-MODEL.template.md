# Threat Model

- **Repository / Component**: `<name>`
- **Last Reviewed**: `<YYYY-MM-DD>`
- **Owner**: `<team or role>`

## 1. System Architecture & Trust Boundaries

- Entry points (public APIs, webhooks, browser UI, CLI, cron/workers, MCP tools):
- Internal trust boundaries (services, tenants, IAM roles, networks):
- Sensitive assets & data stores:

## 2. Attacker Model

- Unauthenticated external actor:
- Authenticated low-privilege / cross-tenant user:
- Malicious dependency, CI input, or untrusted retrieved document/prompt:

## 3. Required Security Properties & Invariants

- Property 1:
- Property 2:

## 4. In-Scope vs Out-of-Scope Notes

- Explicitly out-of-scope components (with engineering justification; reviewers still flag concrete defects if invariants are violated):

## 5. Proof Criteria

- Minimum evidence required to confirm a boundary failure:
