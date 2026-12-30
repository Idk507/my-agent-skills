---
name: claude-api-development
description: "Build reliable Claude API / Anthropic SDK integrations covering tool use, prompt caching, batches, files, citations, and vision. Do not use for Gemini-only code."
domain: 02-ai-engineering
source: https://github.com/anthropics/skills
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills) | License: Apache-2.0 -->
# Claude Api Development

> **Source**: [anthropics/skills](https://github.com/anthropics/skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Checklist
- Enable prompt caching on large stable system prompts/tool definitions.
- Use strict structured tool schemas and validate returned tool arguments before executing side effects.
- Route offline bulk workloads through the Message Batches API for cost efficiency.
- Handle streaming disconnects, rate limits (`429`), and overloaded (`529`) responses with exponential backoff + jitter.
