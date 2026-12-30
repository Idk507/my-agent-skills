---
name: adr-lifecycle
description: "Use when writing, reviewing, superseding, indexing, or linting Architecture Decision Records (MADR 4.0.0) or auditing code changes for ADR compliance. Do not use for trivial formatting commits."
domain: 05-docs-technical-writing
source: https://github.com/0xDarkMatter/claude-mods/blob/main/skills/adr-ops/SKILL.md
license: "MIT"
---
<!-- Attribution: Synthesized from adr/madr v4.0.0, npryce/adr-tools, 0xDarkMatter/claude-mods (adr-ops), skillrecordings/adr-skill, and zircote/adr -->
# ADR Lifecycle & Governance (MADR 4.0.0)

## Lifecycle States
`proposed` -> `accepted` -> (`deprecated` | `superseded by ADR-XXXX` | `rejected`)

## 4-Phase Workflow
1. **Scan**: inspect existing ADRs under `docs/adr/` and check whether any accepted ADR governs the target paths (`python3 scripts/adr_touching.py <paths>`).
2. **Capture Intent**: interview briefly if options, constraints, or decision-makers are missing. Context must contain **only facts true regardless of which option wins**.
3. **Draft (MADR 4.0.0)**: use YAML frontmatter (`status`, `date`, `decision-makers`, `consulted`, `informed`, `paths`, `supersedes`, `superseded-by`), balanced Options (`Good, because` + `Bad, because`), single `## Consequences`, and `## Confirmation` fitness functions / verification checkboxes.
4. **Gate & Index**:
   - Validate integrity & bidirectional supersession: `python3 scripts/adr_lint.py --strict --dir docs/adr`
   - Regenerate index (never hand-edit): `python3 scripts/adr_index.py --dir docs/adr --output docs/adr/README.md`

## Anti-Patterns to Reject
- Blank status or undated record.
- Smuggling the recommendation into `## Context`.
- Sales-pitch options with no honest trade-offs / "Free Lunch" consequences.
- Rewriting an accepted ADR instead of issuing a superseding ADR (minor prose drift uses append-only `## Amendments`).
- One-sided supersession (forgetting to update *both* old and new records).
