---
name: dependency-and-supply-chain-audit
description: "Audit package lockfiles, transitive dependencies, install scripts, and CI supply-chain exposure. Do not use for UI layout tweaks."
domain: 03-qa-testing-security
source: https://github.com/trailofbits/skills
license: "MIT"
---
<!-- Attribution: Synthesized from trailofbits/skills (https://github.com/trailofbits/skills) | License: MIT -->
# Dependency And Supply Chain Audit

> **Source**: [trailofbits/skills](https://github.com/trailofbits/skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Verify lockfiles are committed and frozen in CI (`npm ci`, `uv sync --frozen`, `pip install --require-hashes`).
- Flag unmaintained packages, typosquatting risks, and untrusted `postinstall` lifecycle scripts.
- Prioritize fixes by **exploitability/reachability**, not raw CVE count alone.
