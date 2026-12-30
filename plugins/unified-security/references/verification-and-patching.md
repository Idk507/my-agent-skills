# Adversarial Verification, Reporting & Patch Contract

## Evidence & Severity Rules

- **Boundary failures only**: Confirm an attacker-controlled input crosses a real trust boundary and breaks an enforced security property.
- **No fabricated execution**: Never claim an exploit, scan, or dynamic test ran unless verified tool output exists.
- **Adversarial refutation**: Every `confirmed` finding requires an independent `verifier` different from `reporter`. Unresolvable external facts stay `needs_validation` with explicit `Holds if:` conditions.
- **Severity**: Rate `critical`, `high`, `medium`, `low`, or `info` by realistic likelihood multiplied by impact.

## Final Report Structure (`FINAL-REPORT.md`)

1. **Header**: Target repo/revision, mode used, date, skipped passes, third-party dependency note, and coverage limits.
2. **Confirmed Findings**: Ranked by verified severity, with file/line location, boundary broken, evidence, impact, and remediation.
3. **Cross-Unit Chains & Primitives**: Combined multi-step paths and root-cause groupings.
4. **Needs Validation & Owner Facts**: External deployment/IAM assumptions requiring owner confirmation.
5. **Refuted & Hardening Notes**: Dismissed candidates (with refutation reason) and defense-in-depth improvements.

## Patch Product Contract

- Save minimal unified diffs to `<audit-dir>/patches/<finding-id>.patch`.
- Never auto-apply edits to the target repo, commit, push, or open pull requests.
- Include root cause summary, regression test recommendation, side-effect check, and manual verification steps.
