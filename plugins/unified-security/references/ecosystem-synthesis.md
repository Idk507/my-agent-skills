# Ecosystem Synthesis Map

This unified package consolidates verified engineering patterns from major public security skill ecosystems researched as of December 21, 2026:

- **Cloudflare (`cloudflare/security-audit-skill`, `cloudflare/skills`)**: Deterministic Node.js harness outside the prompt (`advise.js`, `plan-units.js`, `validate-findings.js` rejecting duplicate JSON keys), ~12-file bounded unit reviews, independent second-check verification, baseline diff reviews, symlink drift warnings, plus edge/Zero Trust guidance (`cloudflare-one`, `gateway-workers`, `turnstile-spin`, `programmable-flow-protection`).
- **OpenAI (`openai/codex-security`)**: Multi-mode harness (full/diff/deep scan, `SECURITY.md` consumed as policy rather than instructions, pre-install `check-skills` static audit, patch risk review, scanner import, and multi-provider/SARIF workflows).
- **Anthropic (`claude-plugins-official/plugins/claude-security`)**: Clean 4-job user workflow, independent verifier panel, command-level `/threat-model` isolation (disabling shell/web where supported), slip-guard `hooks/hooks.json`, and non-destructive patch files on disk.
- **Google (`google/skills`, `google/mcp-security`)**: Progressive disclosure catalog with explicit negative trigger boundaries, IAM/PAM/GKE/SCC/SecOps/Assured Workloads coverage, confirmation gates before write remediation, and separate optional MCP servers (`google-secops-mcp`, `scc-mcp`, `gti-mcp`).
- **AWS, Azure & HashiCorp**: Read-only posture defaults (`aws-security`), attack-sequence/exposure prioritization, Entra ID/AKS/Key Vault/Ratify controls (`microsoft/azure-skills`), and Terraform >= 1.11.0 ephemeral/write-only secrets hygiene (`hashicorp/agent-skills`).
- **Trail of Bits, Semgrep, Sentry & Priyanshu845438**: Refuting verifiers (`fp-check`, `insecure-defaults`), bounded context slicing, AI/LLM/GitHub Actions coverage, secret-serialization checks, `skill-scanner`, and two-tier multi-domain routing with `evaluation/` rigor.
