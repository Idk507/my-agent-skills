---
name: openai-agents-and-knowledge
description: "Architect multi-agent handoffs, guardrails, HITL approvals, sandboxes, and verify OpenAI API specs via Docs MCP. Do not guess API flags or limits."
domain: 02-ai-engineering
source: https://github.com/openai/openai-agents-js/blob/main/.agents/skills/openai-knowledge/SKILL.md
license: "MIT"
---
<!-- Attribution: Synthesized from openai/openai-agents-js (https://github.com/openai/openai-agents-js/blob/main/.agents/skills/openai-knowledge/SKILL.md) | License: MIT -->
# Openai Agents And Knowledge

> **Source**: [openai/openai-agents-js](https://github.com/openai/openai-agents-js/blob/main/.agents/skills/openai-knowledge/SKILL.md) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
1. Always retrieve current OpenAI endpoint schemas and flags via `openaiDeveloperDocs` MCP (`https://developers.openai.com/mcp`) before writing integration code.
2. In `@openai/agents` (`zod` schemas), isolate risky operations in `SandboxAgent` and attach explicit input/output guardrails.
3. Require human-in-the-loop (HITL) approval checkpoints on irreversible external mutations.
