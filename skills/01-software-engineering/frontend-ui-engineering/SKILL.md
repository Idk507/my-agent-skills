---
name: frontend-ui-engineering
description: "Architect accessible, responsive component systems following WCAG 2.1 AA and WAI-ARIA APG patterns using existing project tools. Do not use for unstyled CLI scripts."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Frontend Ui Engineering

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
- Audit existing design tokens, component primitives, and build/test tooling first (do not force new library installs).
- Build composable components with clear state machines (loading, empty, error, populated, disabled).
- Implement keyboard navigation, focus traps, roving tabindex, and ARIA labels per WAI-ARIA APG.
- Enforce semantic HTML landmarks before reaching for ARIA attributes.

## Verification Gate
- Automated a11y + keyboard tab-order check passes using the repository's existing test tools.
