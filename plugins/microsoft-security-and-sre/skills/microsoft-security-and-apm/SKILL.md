---
name: microsoft-security-and-apm
description: "Use when working with Microsoft Security (Defender XDR, Sentinel, Entra ID, Purview, Security Copilot), Azure Skills MCP discovery, or microsoft/apm lockfile packaging. Do not substitute for official Microsoft Support."
domain: 03-qa-testing-security
source: https://github.com/microsoft/apm
license: "MIT"
---
<!-- Attribution: Synthesized from microsoft/skills, microsoft/azure-skills, microsoft/apm, Azure/Security-Copilot, and vinayaklatthe/microsoft-security-skills (community) -->
# Microsoft Security, Azure & APM Packaging

## Official Microsoft vs. Community Boundaries
- **Official (`microsoft/`, `Azure/`)**: `microsoft/skills` (175 Azure/Foundry skills), `microsoft/azure-skills` (200+ Azure MCP tools w/ `discover-azure-skills` progressive router), `microsoft/apm` (Apache-2.0 Agent Package Manager), `microsoft/azure-devops-mcp`, `Azure/Security-Copilot`.
- **Community**: `vinayaklatthe/microsoft-security-skills` (88 Defender XDR, Sentinel, Entra ID/PIM, Purview DLP/DSPM-AI, Zero Trust, STRIDE skills).

## Supply-Chain Packaging (`microsoft/apm`)
- Pin agent instructions, skills, hooks, and MCP servers in a single `apm.yml` manifest.
- Commit `apm.lock.yaml` with pinned commits + SHA-256 hashes for reproducible, tamper-evident installs across Copilot, Claude Code, Codex, Cursor, and Gemini CLI.
