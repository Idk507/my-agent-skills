---
name: audit
description: Run a deterministic security audit (full unit-review by default, or diff review against baseline.json).
---
# /unified-security:audit

1. Estimate scope with `node scripts/advise.js --repo <target-dir>`.
2. Present the unit count, recommended worker count, and output directory outside the repo. Wait for user confirmation before starting multi-agent reviews.
3. For a full audit, run `node scripts/plan-units.js --repo <target-dir> --out <audit-dir>/plan.json`.
4. Dispatch `agents/unit-reviewer.md` per unit (read-only), then `agents/verifier-panel.md` independently for every candidate finding, then `agents/cross-unit-analyst.md` for root causes and chains.
5. Validate `<audit-dir>/findings.json` with `node scripts/validate-findings.js`.
6. Write `FINAL-REPORT.md` including explicit coverage gaps and skipped passes.
