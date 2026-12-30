---
paths:
  - "**/*.py"
  - "**/*.js"
  - "**/*.ts"
  - "**/*.tsx"
  - "**/*.sh"
  - ".github/workflows/**"
---
# Rule: Secure Coding Baseline (Glob-Scoped)

<!-- Sources: https://github.com/trailofbits/skills | https://github.com/alirezarezvani/claude-skills | https://github.com/addyosmani/agent-skills -->

1. Never pass untrusted input into `eval()`, `exec()`, `subprocess(..., shell=True)`, `os.system()`, or unparameterized SQL.
2. Prevent XSS: avoid `innerHTML`, `outerHTML`, `document.write`, or unsanitized `dangerouslySetInnerHTML`.
3. Validate external inputs at trust boundaries using explicit schemas (Zod, Pydantic, JSON Schema).
4. Use constant-time comparisons for secrets/HMAC signatures; never commit `.env` or private keys.
5. In GitHub Actions, pin third-party actions to full commit SHAs and guard against script injection from PR titles/bodies (`agentic-actions-auditor` pattern).
6. Run `dependency-audit` / lockfile verification before adding new dependencies.
