---
name: semgrep-yara-static-analysis
description: "Author Semgrep rules, variant rules, CodeQL checks, and YARA malware detection signatures with true/false-positive test fixtures. Do not use for copy editing."
domain: 03-qa-testing-security
source: https://github.com/trailofbits/skills
license: "MIT"
---
<!-- Attribution: Synthesized from trailofbits/skills (https://github.com/trailofbits/skills) | License: MIT -->
# Semgrep Yara Static Analysis

> **Source**: [trailofbits/skills](https://github.com/trailofbits/skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Rule Authoring Standards
- Pair every Semgrep rule with `ruleid:` (must match) and `ok:` (must NOT match) test cases.
- Use taint-mode rules for source-to-sink dataflow vulnerabilities rather than fragile regexes.
- Keep YARA rules specific with bounded strings and clean metadata (author, date, reference, hash).
- Emit machine-readable SARIF output for CI integration.
