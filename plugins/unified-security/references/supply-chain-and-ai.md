# Supply Chain, CI/CD & AI Agent Security Reference

Load this module when auditing dependencies, GitHub Actions, build pipelines, LLM/RAG apps, MCP servers, or agent skills.

## Dependencies & Software Supply Chain

- Treat advisories (for example from OSV or Trivy) as leads requiring reachability and exploitability checks, not automatic critical bugs.
- Audit install scripts, abandoned upstreams, typosquats, lockfile integrity, and build provenance (SLSA, Sigstore, TUF).
- Obtain explicit user confirmation before sending private package manifests to external advisory APIs.

## CI/CD & GitHub Actions

- Pin third-party actions to full commit SHAs rather than mutable branch/tag names.
- Flag untrusted `pull_request_target` checkouts, expression/script injection (`${{ github.event.* }}` inside `run:`), and overly broad `GITHUB_TOKEN` permissions.
- Separate untrusted inference/build jobs from privileged SARIF upload or publishing jobs.

## AI, LLM, RAG & Tool-Using Agents

- Separate trusted system instructions from untrusted retrieved documents, web pages, emails, and tool outputs.
- Enforce tenant isolation in vector stores, embeddings, and conversation memory.
- Gate high-impact tool calls (writes, sends, deletes, network egress) with explicit authorization checks and least-privilege scopes; test policy denial with stubbed synthetic outputs.
- Protect against unbounded token/cost loops and accidental secret leakage via tool arguments or traces.

## Third-Party Agent Skills & MCP Servers

- Run `python3 scripts/check-skill-safety.py <dir>` and review with `agents/skill-auditor.md` in an isolated workspace before installing.
- Check for alignment between `description`, `SKILL.md`, hooks, scripts, and MCP endpoints; prefer read-only baseline scopes and disable unused MCP servers.
