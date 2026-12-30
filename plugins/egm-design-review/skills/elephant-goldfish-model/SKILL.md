---
name: elephant-goldfish-model
description: "Use for complex architectural changes requiring strict No-Code planning (Elephant) followed by isolated zero-context adversarial review (Goldfish Protocol). Do not use for small bug fixes."
domain: 02-ai-engineering
source: https://github.com/google/elephant-goldfish-model
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from google/elephant-goldfish-model (Apache-2.0, 27.5k stars, Oct 2026) -->
# Elephant-Goldfish Model (EGM) Workflow

## Three Roles
- **Elephant** (full-context planning session): **STRICT "No Code" rule**. Produces `concepts_brief.md` and `design_draft.md`.
- **Goldfish** (stateless, zero-context read-only subagents): see ONLY the design doc + explicitly referenced files — zero planning transcript.
- **Human**: executive reviewer approving design trade-offs before implementation begins.

## Hard Isolation Gate
If the host harness cannot spawn genuinely fresh isolated subagents, **halt the review** rather than running a same-context fake review.

## Workflow Stages
1. `/egm-brainstorm` -> ideation, contrarian & cost/token-economics lens -> `concepts_brief.md`.
2. `/egm-draft` -> iterative `design_draft.md` paused after each section for human feedback.
3. `/egm-review design_draft.md` (**Goldfish Protocol**):
   - **Pass 1 — Comprehension Check**: naive reader summarizes plan back; flags undefined terms/acronyms.
   - **Pass 2 — Antagonistic Review**: hostile critic + skeptical architect hunt complexity, scaling, edge cases, hidden deps.
   - **Pass 3 — Implementation Readiness**: strict GO/NO-GO verifying exact file paths, schemas, and function signatures.
4. **Resolve** -> walk findings with human; archive approved doc under `docs/designs/`.

## Cost Caveat (TokenOps)
EGM spawns 5–6 fresh subagents re-reading the doc from scratch. Reserve it for medium/large architectural changes—do NOT run on small bug fixes, and pair with `loop-breaker` / `burnstop`.
