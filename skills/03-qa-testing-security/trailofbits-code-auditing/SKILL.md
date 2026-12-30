---
name: trailofbits-code-auditing
description: "Perform structured security research: entry-point analysis, differential review, variant analysis, CVSS scoring, and SARIF reporting. Do not use for cosmetic CSS tweaks."
domain: 03-qa-testing-security
source: https://github.com/trailofbits/skills
license: "CC-BY-SA-4.0 / MIT"
---
<!-- Attribution: Synthesized from trailofbits/skills (https://github.com/trailofbits/skills) | License: CC-BY-SA-4.0 / MIT -->
# Trailofbits Code Auditing

> **Source**: [trailofbits/skills](https://github.com/trailofbits/skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `CC-BY-SA-4.0 / MIT`

## Core Audit Modules
- **Entry-Point Analyzer**: enumerate every external input surface (HTTP, CLI, RPC, smart contract, file parser).
- **Differential Review**: focus deep auditing on security-sensitive diff hunks and trust-boundary changes.
- **Variant Analysis**: once one bug is confirmed, search the entire codebase for structurally similar patterns.
- **Insecure Defaults & Sharp Edges**: flag footgun APIs, weak crypto defaults, and fail-open auth checks.
- **FP Check & CVSS Scoring**: eliminate false positives via reachability/exploitability proof before assigning severity.
- **Agentic Actions Auditor**: inspect GitHub Actions workflows triggered by untrusted PRs for prompt/script injection.
