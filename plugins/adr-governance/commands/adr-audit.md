---
name: adr-audit
description: Check modified files against accepted ADRs for compliance and lint integrity.
user-invocable-only: true
---
Delegate to `adr-compliance` and run `adr_lint.py --strict` + `adr_touching.py`.
