---
name: debugging-and-error-recovery
description: "Execute five-step root-cause triage (reproduce, localize, reduce, fix, guard) with stop-the-line discipline. Do not apply blind guess-and-patch edits."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Debugging And Error Recovery

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## 5-Step Triage
1. **Reproduce**: confirm reliable failure with minimal command/input.
2. **Localize**: narrow stack trace, logs, or `git bisect` to exact module/line.
3. **Reduce**: strip unrelated state into a minimal repro case.
4. **Fix**: address root cause (not symptoms).
5. **Guard**: add a regression test proving the failure cannot silently return.
