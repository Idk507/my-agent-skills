---
name: mcp-builder
description: "Design, implement, and evaluate Model Context Protocol (MCP) servers in Python (FastMCP) or TypeScript. Do not use for simple local CLI scripts."
domain: 02-ai-engineering
source: https://github.com/anthropics/skills/tree/main/skills/mcp-builder
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/mcp-builder) | License: Apache-2.0 -->
# Mcp Builder

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Design Workflow
1. Confirm an MCP server is the smallest interface (typed remote service/stateful tool vs local CLI).
2. Design concise, action-oriented tool names, unambiguous JSON Schema parameters, and paginated/bounded outputs to protect agent context.
3. Return actionable error messages telling the agent *how* to recover (not raw tracebacks).
4. Handle auth securely via env/OAuth; never expose secrets in tool responses.
5. Author an evaluation suite testing tool selection accuracy, edge cases, and error recovery.

## Verification Gate
- Verify stdio or HTTP transport handshake, schema validation, and bounded response sizes.
