# AI Agent Ecosystem Pack

A curated, cross-harness pack of **93 core skills**, **19 specialized subagents**, **12 standalone plugins** (24 additional plugin skills, 18 plugin subagents — **117 skills & 37 agents total**), **11 core slash commands**, **4 policy rules**, and **lifecycle hooks** — built for Claude Code, Google Antigravity, Gemini CLI, OpenAI Codex, Cursor, VS Code/Copilot, Amp, Goose, and OpenCode.

> **Transparency Note:** Files in this pack are newly authored, syntactically verified implementations grounded in upstream specs, papers, and issue reports cited in [`CITATIONS.md`](./CITATIONS.md).

---

## Table of Contents

- [Repository Structure](#repository-structure)
- [Architecture & Interface Selection](#architecture--interface-selection)
- [Quick Start & Cross-Agent Setup](#quick-start--cross-agent-setup)
- [Core Skills Reference (93 Skills)](#core-skills-reference-93-skills)
- [Core Subagents Reference (19 Agents)](#core-subagents-reference-19-agents)
- [Standalone Plugins & Setup Guides (12 Plugins)](#standalone-plugins--setup-guides-12-plugins)
- [Slash Commands, Rules & Hooks](#slash-commands-rules--hooks)
- [MCP Server Setup](#mcp-server-setup)
- [Validation & Maintenance](#validation--maintenance)
- [Known Follow-Ups & Portability Notes](#known-follow-ups--portability-notes)

---

## Repository Structure

```text
my-agent-skills/
├── AGENTS.md                  # Cross-agent discovery paths & working protocol
├── CLAUDE.md                  # Claude Code orchestration, context budget & gates
├── CONSTRAINTS.md             # Floor rules (block) & ratchet metrics (warn)
├── CITATIONS.md               # Upstream specs, papers & attribution
├── catalog.json               # Auto-generated index (run scripts/build_catalog.py)
├── .gitignore                 # Ignores __pycache__, worktrees, local state
├── .mcp.json                  # Active MCP servers (canonical source of truth)
├── mcp.recommended.json       # Optional recommended MCP servers (13 entries)
├── skills/                    # 93 core skills in 6 domain folders
│   ├── 01-software-engineering/       (35)
│   ├── 02-ai-engineering/             (13)
│   ├── 03-qa-testing-security/        (14)
│   ├── 04-data-science-analytics/     (10)
│   ├── 05-docs-technical-writing/     (10)
│   └── 06-business-product-marketing/ (11)
├── agents/                    # 19 isolated subagent specs across 6 domains
├── plugins/                   # 12 standalone, installable plugin suites
│   ├── adr-governance/
│   ├── agent-testing-ladder/
│   ├── egm-design-review/
│   ├── genius-thinking/
│   ├── microsoft-security-and-sre/
│   ├── playwright-automation/
│   ├── project-memory/
│   ├── ralph-loop/
│   ├── research/
│   ├── swarm/
│   ├── token-economizer-ops/
│   └── unified-security/
├── .claude/
│   ├── settings.json          # Permissions & lifecycle hook wiring
│   ├── commands/              # 11 user-invoked slash commands
│   ├── rules/                 # 4 auto-loaded / glob-scoped policy rules
│   ├── hooks/                 # 5 Python hook/validator scripts + config
│   └── plugins/               # marketplace.json + cross-harness manifests
└── scripts/
    ├── install_pack.py        # Cross-agent symlink/copy skill installer
    ├── sync_mcp.py            # Sync .mcp.json -> Codex TOML & Antigravity JSON
    ├── build_catalog.py       # Rebuilds catalog.json (skills, agents, plugins)
    └── validate_pack.py       # Validates JSON, Python AST, frontmatter, budgets
```

---

## Architecture & Interface Selection

Follow **Command -> Subagent -> Skill** orchestration:
1. **Slash Command** (`.claude/commands/`) — explicit user entry point (never auto-fired by the model).
2. **Subagent** (`agents/` or `plugins/*/agents/`) — isolated context window with scoped `tools`, `model`, `maxTurns`, and preloaded `skills`.
3. **Skill** (`skills/` or `plugins/*/skills/`) — progressive-disclosure `SKILL.md` loaded on demand (all kept well under the 500-line / 45 KiB budget).

| Need | Use |
|---|---|
| Deterministic local action | CLI script (`scripts/`) |
| Reusable instructions + assets | Skill (`SKILL.md` + `scripts/` / `references/`) |
| Isolated context + persona + scoped tools | Subagent (`agents/*.md`) |
| Guaranteed lifecycle enforcement | Hook (`.claude/hooks/` / `plugins/*/hooks/`) |
| Distributable multi-component suite | Standalone Plugin (`plugins/*/`) |
| Typed remote service/tool integration | MCP server (`.mcp.json`) |

---

## Quick Start & Cross-Agent Setup

### Prerequisites
- **Python 3.10+** (for `scripts/*.py` and core hooks)
- **Node.js 18+** (for `npx` MCP servers and `unified-security` / `swarm` JS hooks & scripts)
- **Git** (for worktrees, diff verification, and `plan-units.js`)

### 1. Install Core Skills into Your Agent Harness

Use [`scripts/install_pack.py`](./scripts/install_pack.py) to symlink (default) or copy skills from `skills/` into any supported harness:

```bash
# Preview before installing
python scripts/install_pack.py --target claude --scope project --dry-run

# Install globally or into a target project (--mode symlink | copy)
python scripts/install_pack.py --target claude --scope project --dest /path/to/repo --mode symlink
python scripts/install_pack.py --target antigravity --scope global --mode symlink
python scripts/install_pack.py --target codex --scope global --mode copy

# Install only one domain folder
python scripts/install_pack.py --target cursor --scope project --domain 03-qa-testing-security
```

| `--target` | Project Scope | Global Scope |
|---|---|---|
| `claude` | `.claude/skills/` | `~/.claude/skills/` |
| `antigravity` | `.agents/skills/` | `~/.gemini/config/skills/` |
| `gemini` | `.gemini/skills/` | `~/.gemini/skills/` |
| `codex` | `.codex/skills/` | `~/.codex/skills/` |
| `cursor` | `.cursor/skills/` | `~/.cursor/skills/` |
| `vscode` | `.github/skills/` | `~/.github/skills/` |
| `amp` | `.amp/skills/` | `~/.amp/skills/` |
| `goose` | `.config/goose/skills/` | `~/.config/goose/skills/` |
| `opencode` | `.opencode/skills/` | `~/.opencode/skills/` |

> **Note:** `install_pack.py` currently installs `skills/` only. To use `agents/`, `.claude/commands/`, `.claude/rules/`, `.claude/settings.json`, or `plugins/`, either run directly inside this repository or copy those directories into your target repo.

### 2. Configure Local Overrides (Optional)
```bash
cp .claude/settings.local.json.example .claude/settings.local.json
cp .claude/hooks/config/hooks-config.local.json.example .claude/hooks/config/hooks-config.local.json
```

### 3. Verify Your Setup
```bash
python scripts/validate_pack.py
python .claude/hooks/scripts/eval_hooks_validator.py .
python scripts/build_catalog.py
```

---

## Core Skills Reference (93 Skills)

All 93 core skills use valid YAML frontmatter (`name`, `description`, etc.) and stay well under the 500-line / 45 KiB budget.

### `01-software-engineering` (35)
| Skill | When to use |
|---|---|
| `agents-md-and-claude-md-generator` | Generate concise, high-signal `AGENTS.md` and `CLAUDE.md` repository instruction files. |
| `api-and-interface-design` | Contract-first REST/GraphQL/RPC API design, schemas, and error semantics. |
| `backend-python-fastapi` | Build production Python 3.12+ / FastAPI services with Pydantic v2, async I/O, logging, and tests. |
| `better-auth-setup` | Configuring Better Auth providers, 2FA, organizations, sessions, and diagnostics. |
| `cloud-architecture-design` | Design or review AWS, Azure, or GCP architecture with Well-Architected trade-offs and diagrams. |
| `cloud-cost-optimization` | Find and reduce cloud spend without breaking reliability targets. |
| `cloudflare-workers-edge` | Building/deploying Cloudflare Workers, Durable Objects, Agents SDK, and Turnstile. |
| `code-simplification` | Reducing complexity safely (Chesterton's Fence, Rule of 500). |
| `codebase-onboarding-mapper` | Map an unfamiliar repository into a concise architecture and onboarding guide. |
| `constraint-driven-development` | Setting `CONSTRAINTS.md` floor rules, ratchet metrics, and exceptions before editing. |
| `core-web-vitals` | Diagnosing and fixing LCP, INP, and CLS metrics. |
| `database-and-migrations` | Optimize SQL schemas, indexing, `EXPLAIN ANALYZE`, and zero-downtime database migrations. |
| `deprecation-and-migration` | Planning deprecations, backward-compatible DB/API migrations, and dead-code removal. |
| `design-systems-and-tokens` | Create or extend design tokens (primitive/semantic/component layers; light & dark themes). |
| `devops-docker-cicd` | Authoring multi-stage Dockerfiles, Compose stacks, and GitHub Actions CI/CD. |
| `frontend-design` | Crafting distinctive UI aesthetics, typography, color, spacing, and motion. |
| `frontend-ui-engineering` | Architecting WCAG 2.1 AA / WAI-ARIA APG accessible component systems. |
| `gsap-motion-systems` | Building accessible GSAP animations with ScrollTrigger and `@gsap/react`. |
| `incremental-implementation` | Delivering features in thin, test-verified, rollback-friendly vertical slices. |
| `infrastructure-as-code` | Write and review Terraform or OpenTofu safely: modules, state, plan review, and drift. |
| `k8s-and-cloud-architecture` | Generating hardened Kubernetes manifests and scalable backend architectures. |
| `netlify-serverless` | Configuring Netlify Functions, Edge Functions, Blobs, DB, CDN, and AI Gateway. |
| `observability-and-instrumentation` | Adding structured logging, RED metrics, OpenTelemetry tracing, and alerts. |
| `planning-and-task-breakdown` | Decompose specs into small, atomic, verifiable vertical slices in `tasks/plan.md` & `tasks/todo.md`. |
| `react-best-practices` | Optimizing React/Next.js RSC, composition, and data-fetching patterns. |
| `react-native-and-upgrades` | Applying React Native performance practices and staged version upgrades. |
| `senior-architect` | Design scalable software architectures, ADRs, system boundaries, and trade-off matrices. |
| `shipping-and-launch` | Running pre-launch checklists, staged rollouts, sign-off, and rollback checks. |
| `spec-driven-development` | Writing `SPEC.md` contracts, edge cases, and acceptance criteria pre-coding. |
| `stripe-integrations` | Implementing Stripe Checkout, Billing subscriptions, and idempotent webhooks. |
| `ux-heuristic-review` | Review an interface against usability heuristics and report ranked problems with fixes. |
| `ux-research-and-flows` | Define users, jobs, flows, and screen states before drawing UI. |
| `ux-writing` | Write clear interface copy: buttons, errors, empty states, confirmations, and onboarding. |
| `vercel-deploy-and-optimize` | Deploying, configuring env vars, and optimizing Next.js/AI SDK on Vercel. |
| `web-performance` | Optimizing critical rendering path, bundling, images, fonts, caching, and TTFB. |

### `02-ai-engineering` (13)
| Skill | When to use |
|---|---|
| `claude-api-development` | Building Anthropic SDK / Claude API apps (tools, caching, batches, vision). |
| `context-engineering` | Structuring rules, packing context, managing token budgets, and avoiding rot. |
| `eval-hooks` | Auditing and validating agent hook configs across events, matchers, and scopes. |
| `gemini-api-and-live-dev` | Building Gemini API, CLI, RAG embeddings, and Live API streaming apps. |
| `huggingface-ml-workflows` | Running HF CLI, dataset curation, SFT training, evals, and GGUF conversion. |
| `llm-optimization-and-inference` | Optimize LLM serving latency/throughput (quantization, distillation, prefix caching, batching). |
| `mcp-builder` | Designing, building, and evaluating Python (FastMCP) or TypeScript MCP servers. |
| `multi-agent-orchestration` | Cost-aware multi-agent fan-out, worktree isolation, and bounded loops. |
| `openai-agents-and-knowledge` | Architecting OpenAI multi-agent handoffs, guardrails, HITL, and Docs MCP checks. |
| `rag-and-agent-evals` | Designing RAG pipelines (chunking, hybrid search, reranking) and eval harnesses. |
| `skill-creator` | Scaffolding (`scripts/scaffold_skill.py`), validating, and benchmarking Agent Skills. |
| `skill-eval-and-benchmarking` | Measuring skill trigger precision, routing collisions, token cost, and lift. |
| `using-agent-skills` | Meta-router selecting the smallest matching skill, subagent, command, or hook. |

### `03-qa-testing-security` (14)
| Skill | When to use |
|---|---|
| `accessibility-wcag-audit` | Auditing/remediating WCAG 2.1 AA contrast, keyboard focus, ARIA, and forms. |
| `code-review-and-quality` | Five-axis code review (correctness, security, performance, maintainability, tests). |
| `compliance-and-risk-readiness` | Checklists/risk registers for SOC 2, ISO 27001/42001/13485, GDPR, EU AI Act. |
| `debugging-and-error-recovery` | Five-step root-cause triage (reproduce, localize, reduce, fix, guard). |
| `dependency-and-supply-chain-audit` | Auditing lockfiles, transitive dependencies, install scripts, and CI supply chain. |
| `doubt-driven-development` | Adversarial fresh-context critique of non-trivial technical decisions. |
| `security-and-hardening` | Auditing/hardening against OWASP Top 10:2025, auth/authz, secrets, supply chain. |
| `semgrep-yara-static-analysis` | Authoring Semgrep, CodeQL, and YARA detection rules with test fixtures. |
| `sentry-error-debugging` | Debug production errors, performance traces, and regressions using Sentry workflows. |
| `test-driven-development` | Applying Red-Green-Refactor, test pyramid, DAMP over DRY, and Beyoncé Rule. |
| `threat-hunting-and-forensics` | Hunt threats using Sigma detection rules and conduct structured DFIR investigations. |
| `trailofbits-code-auditing` | Deep security research: entry-point, differential, and variant analysis, CVSS, SARIF. |
| `web-quality-audit` | Full web audit across CWV, accessibility, SEO, best practices, agentic browsing. |
| `webapp-testing` | End-to-end Playwright testing of local web apps (server, console, network). |

### `04-data-science-analytics` (10)
| Skill | When to use |
|---|---|
| `csv-and-data-visualization` | Profiling CSV datasets and generating D3.js or Matplotlib/Seaborn charts. |
| `d3-data-visualization` | Create interactive D3.js charts and bespoke data visualizations for web apps and reports. |
| `data-pipeline-and-sql-tuning` | Building idempotent ETL/ELT pipelines, schema checks, and SQL tuning. |
| `duckdb-analytics` | Querying Parquet/CSV/JSON and running fast local analytics with DuckDB. |
| `experimentation-and-ab-testing` | Designing A/B tests, power/sample size, guardrails, and unbiased readouts. |
| `exploratory-data-analysis` | Profile data quality, missingness, distributions, outliers, leakage, and correlations. |
| `ml-modeling-and-feature-engineering` | Build leak-free ML pipelines with baselines, cross-validation, calibration, and SHAP. |
| `postgres-and-neon-optimization` | Tuning PostgreSQL/Neon schemas, indexes, EXPLAIN plans, pooling, and egress. |
| `scientific-research-databases` | Querying PubMed, arXiv, OpenAlex, UniProt, PDB, AlphaFold, ClinVar, ChEMBL, gnomAD. |
| `xlsx-and-spreadsheet-workflows` | Analyzing and building Excel/CSV/TSV workbooks with dynamic formulas and charts. |

### `05-docs-technical-writing` (10)
| Skill | When to use |
|---|---|
| `api-and-sdk-documentation` | Authoring OpenAPI 3.1 specs, quickstarts, SDK references, and error guides. |
| `content-research-writer` | Research and write articles, blogs, and whitepapers with verified inline citations. |
| `doc-coauthoring` | Iteratively co-authoring specs, proposals, and RFCs with reader-testing. |
| `documentation-and-adrs` | Writing ADRs, checking doc-vs-code git drift, and maintaining changelogs. |
| `docx-workflows` | Creating, redlining (tracked changes), validating, and inspecting `.docx` files. |
| `internal-comms` | Drafting 3P updates, status reports, leadership briefs, FAQs, and postmortems. |
| `notion-knowledge-workflows` | Capture knowledge from conversations into Notion docs, meeting prep, and task boards. |
| `pdf-workflows` | Extracting text/tables, merging/splitting, OCR, and filling PDF forms. |
| `pptx-workflows` | Creating, editing, analyzing, and visually inspecting `.pptx` decks. |
| `writing-guidelines` | Enforcing clear, active-voice, scannable, filler-free technical prose. |

### `06-business-product-marketing` (11)
| Skill | When to use |
|---|---|
| `cfo-review` | Running a 6-question executive financial review (`GREEN`/`YELLOW`/`RED` verdict). |
| `competitive-ads-and-research` | Extract and analyze competitor messaging, positioning, ads, and differentiation. |
| `copywriting-and-content` | Write high-converting landing pages, email campaigns, ad copy, and posts. |
| `figma-to-code-and-motion` | Translating Figma MCP tokens, Code Connect, and motion specs into code. |
| `finance-modeling-and-metrics` | Modeling SaaS unit economics, DCF, budgets, burn multiple, and gross margin. |
| `interview-me` | Asking one-at-a-time clarifying questions on underspecified product/eng asks. |
| `lead-research-assistant` | Identify, enrich, and qualify high-intent sales leads with tailored outreach hooks. |
| `marketing-cro-and-gtm` | Planning GTM launches, CRO experiments, positioning, and sales collateral. |
| `product-discovery-and-prd` | Authoring PRDs, RICE tables, UX research syntheses, and sprint snapshots. |
| `resend-email-systems` | Building Resend API / React Email transactional flows, webhooks, SPF/DKIM/DMARC. |
| `seo-and-aeo-optimization` | Auditing technical SEO, schema.org JSON-LD, and AEO (Lighthouse SEO >= 95). |

---

## Core Subagents Reference (19 Agents)

All subagents live in `agents/<domain>/<name>.md` and specify `model`, `tools`, `maxTurns`, and preloaded `skills` (except `cross-verifier`, which is tool-restricted to read-only verification).

| Agent | Domain | Model | Pattern / Role | Preloaded Skills | When to use |
|---|---|---|---|---|---|
| `ci-cd-devops-engineer` | `01-software-engineering` | `sonnet` | Hardened DevOps Builder | `devops-docker-cicd`, `k8s-and-cloud-architecture`, `observability-and-instrumentation` | CI/CD pipelines, Dockerfiles, K8s/cloud IAM, rollback runbooks |
| `cloud-architect` | `01-software-engineering` | `inherit` | Cloud & IaC Reviewer | — | Architecture or IaC reviews against reliability, security, and cost |
| `fullstack-architect` | `01-software-engineering` | `opus` | Staff Architect | `spec-driven-development`, `api-and-interface-design`, `incremental-implementation` | End-to-end architecture, API contracts, data models, `SPEC.md` plans |
| `refactoring-specialist` | `01-software-engineering` | `sonnet` | Behavior-Preserving Refactorer | `code-simplification`, `test-driven-development` | Complexity reduction with pre/post test verification |
| `ux-critic` | `01-software-engineering` | `inherit` | Fresh-Eyes UX Reviewer | — | Usability and visual design critique after building or changing a screen |
| `web-performance-auditor` | `01-software-engineering` | `sonnet` | Read-only CWV Auditor (Quick/Deep) | `core-web-vitals`, `web-performance`, `web-quality-audit` | LCP/INP/CLS, bundle & trace audits (`/webperf`, `/ship`) |
| `ai-agent-architect` | `02-ai-engineering` | `opus` | AI Systems & MCP Architect | `mcp-builder`, `multi-agent-orchestration`, `context-engineering`, `rag-and-agent-evals` | Multi-agent workflows, MCP servers, RAG, eval harnesses |
| `cross-verifier` | `02-ai-engineering` | `inherit` | Independent Read-only Diff Verifier (`PASS`/`PASS_WITH_GAPS`/`FAIL`) | — (no edits allowed; `disallowedTools: Edit, Write, NotebookEdit`) | Post-edit adversarial cross-check of diffs, tests, contracts, docs |
| `skill-extractor-and-memory-analyst` | `02-ai-engineering` | `sonnet` | Skill Authoring & Hook Auditor | `skill-creator`, `skill-eval-and-benchmarking`, `eval-hooks` | Extracting trajectories into validated `SKILL.md` bundles & auditing hooks |
| `accessibility-auditor` | `03-qa-testing-security` | `sonnet` | Read-only WCAG 2.1 AA Auditor | `accessibility-wcag-audit`, `web-quality-audit` | Semantic HTML, ARIA APG, keyboard focus, contrast audits |
| `code-reviewer` | `03-qa-testing-security` | `opus` | Read-only Five-Axis Staff Reviewer | `code-review-and-quality` | PR/diff review separating new vs pre-existing issues (`/review`, `/ship`) |
| `security-auditor` | `03-qa-testing-security` | `opus` | Read-only AppSec & Supply-Chain Auditor | `security-and-hardening`, `trailofbits-code-auditing`, `dependency-and-supply-chain-audit` | OWASP Top 10:2025, threat modeling, taint tracing (`/ship`) |
| `test-engineer` | `03-qa-testing-security` | `sonnet` | QA & Test Implementation Specialist | `test-driven-development`, `webapp-testing` | Unit/integration coverage, Prove-It patterns, Playwright E2E (`/ship`) |
| `data-and-sql-analyst` | `04-data-science-analytics` | `sonnet` | SQL / DuckDB / Analytics Engineer | `duckdb-analytics`, `postgres-and-neon-optimization`, `xlsx-and-spreadsheet-workflows`, `csv-and-data-visualization` | Reproducible SQL/DuckDB/CSV analytics, join checks, charts/sheets |
| `scientific-research-agent` | `04-data-science-analytics` | `opus` | Biomedical & Literature Researcher | `scientific-research-databases` | Genomics, protein, and biomedical API queries with provenance IDs |
| `document-production-specialist` | `05-docs-technical-writing` | `sonnet` | Document Rendering & QA Specialist | `docx-workflows`, `pdf-workflows`, `pptx-workflows`, `internal-comms` | Creating & visually inspecting `.docx`, `.pdf`, `.pptx` deliverables |
| `technical-writer` | `05-docs-technical-writing` | `sonnet` | Documentation & Drift-Check Author | `documentation-and-adrs`, `api-and-sdk-documentation`, `writing-guidelines`, `doc-coauthoring` | ADRs, OpenAPI docs, RFCs, onboarding guides, internal comms |
| `cfo-executive-advisor` | `06-business-product-marketing` | `opus` | Executive Financial Advisor (`GREEN`/`YELLOW`/`RED`) | `cfo-review`, `finance-modeling-and-metrics` | 6-question CFO review, burn multiple, LTV/CAC, sensitivity (`/cfo-review`) |
| `product-strategist` | `06-business-product-marketing` | `sonnet` | Product, GTM & SEO/AEO Strategist | `interview-me`, `product-discovery-and-prd`, `marketing-cro-and-gtm`, `seo-and-aeo-optimization` | Discovery interviews, PRDs, RICE tables, GTM, SEO/AEO |

### Common Agent Patterns
- **Parallel Ship Gate (`/ship`):** Fan out `code-reviewer`, `security-auditor`, `test-engineer`, and `web-performance-auditor` in parallel before merging.
- **Independent Verification Gate (`cross-verifier`):** Run after any non-trivial edit to verify diffs, contracts, and test evidence with zero write access (`maxTurns: 12`).
- **Build-then-Audit Loop:** Pair a builder (`fullstack-architect`, `ci-cd-devops-engineer`, `refactoring-specialist`) with a read-only auditor (`security-auditor`, `accessibility-auditor`, `web-performance-auditor`).

---

## Standalone Plugins & Setup Guides (12 Plugins)

Load any standalone plugin locally in Claude Code with:
```bash
claude --plugin-dir ./plugins/<plugin-name>
```
Or reference the curated catalog in [`.claude/plugins/marketplace.json`](./.claude/plugins/marketplace.json).

### 1. `playwright-automation` (v2.0.0)
- **What it solves:** Flaky E2E tests, selector drift, command injection in server wrappers, and healers masking real bugs.
- **Components:** Skill `playwright-browser-testing` · Agents `playwright-planner`, `playwright-generator`, `playwright-healer` · Commands `/pw-init`, `/pw-generate`, `/pw-fix`, `/pw-review` · Script `scripts/with_server_safe.py` · Reference `skills/playwright-browser-testing/references/review-rubric-20.md`.
- **When to use:** Writing, debugging, healing, or scoring Playwright E2E test suites.
- **Setup:**
  ```bash
  # Load plugin
  claude --plugin-dir ./plugins/playwright-automation

  # Initialize Playwright agents (optional)
  npx playwright init-agents --loop=claude   # or codex | vscode

  # Run local app + test safely (no shell=True)
  python plugins/playwright-automation/skills/playwright-browser-testing/scripts/with_server_safe.py \
    --server "npm run dev" --port 5173 -- python test_script.py
  ```
  Requires `@playwright/mcp` (configured in `.mcp.json`) or `@playwright/cli`.

### 2. `adr-governance` (v2.0.0)
- **What it solves:** Undocumented architecture decisions, one-sided supersession, and doc-vs-code drift.
- **Components:** Skill `adr-lifecycle` (MADR 4.0.0) · Agents `adr-author`, `adr-compliance` · Commands `/adr-new`, `/adr-audit`, `/adr-supersede` · Scripts `adr_lint.py`, `adr_index.py`, `adr_touching.py` · Template `templates/adr-madr-4.md`.
- **When to use:** Recording architectural decisions, enforcing ADR compliance before editing governed paths, and keeping `docs/adr/README.md` indexed.
- **Setup:**
  ```bash
  mkdir -p docs/adr
  python plugins/adr-governance/skills/adr-lifecycle/scripts/adr_lint.py --strict --dir docs/adr
  python plugins/adr-governance/skills/adr-lifecycle/scripts/adr_index.py --dir docs/adr --output docs/adr/README.md
  ```
  Note: `adr_touching.py` exits `3` if `docs/adr/` is missing and `10` if a target path is governed by an ADR.

### 3. `ralph-loop` (v2.0.0)
- **What it solves:** Unbounded autonomous loops, cross-session hijacking, and infinite Stop-hook wedges.
- **Components:** Skill `ralph-autonomous-loop` · Commands `/ralph-loop`, `/cancel-ralph` · Script `skills/ralph-autonomous-loop/scripts/ralph_stop_hook.py` · Templates `prd.json`, `PROMPT.md`.
- **When to use:** Running bounded, dual-condition-exit autonomous iteration loops over a structured `prd.json` backlog.
- **Setup:**
  1. Copy `templates/prd.json` and `templates/PROMPT.md` into your project.
  2. Create `.claude/ralph-loop.local.md` with `active: true`, a non-empty `session_id`, `iteration`, `max_iterations` (default `10`), and `completion_promise`.
  3. Wire `ralph_stop_hook.py` to your `Stop` hook (not auto-wired by a `hooks/hooks.json` inside the plugin yet).

### 4. `egm-design-review` (v2.0.0)
- **What it solves:** Self-review confirmation bias and unchallenged architectural specs.
- **Components:** Skill `elephant-goldfish-model` · Agents `egm-antagonistic-reviewer`, `egm-comprehension-checker`, `egm-readiness-reviewer` · Command `/egm-review`.
- **When to use:** Before committing to major designs — uses a No-Code Elephant planner plus hard-isolated zero-context Goldfish reviewers.
- **Setup:**
  ```bash
  claude --plugin-dir ./plugins/egm-design-review
  mkdir -p docs/designs
  ```
  Requires a host that supports spawning isolated zero-context subagents (the skill mandates halting if unavailable).

### 5. `token-economizer-ops` (v2.0.0)
- **What it solves:** Runaway/redundant tool calls, bloated token spend, and hook lockouts.
- **Components:** Skill `token-economizer` · Commands `/token-audit`, `/budget-reset` · Hook scripts `hooks/scripts/loop_breaker_hook.py` (`PreToolUse`) and `hooks/scripts/burnstop_hook.py` (`Stop`) — already wired in root `.claude/settings.json`.
- **When to use:** Controlling agent loops and context/token budgets during long sessions.
- **Setup (optional environment variables):**
  - `LB_CONSECUTIVE_THRESHOLD` (default `5`), `LB_CYCLE_REPS` (default `4`), `LB_MAX_TOOL_CALLS` (default `0` = unlimited)
  - `LB_STATE_DIR` (default `~/.claude/loop-breaker/state`)
  - `BURNSTOP_MAX_TURNS` (default `0` = unlimited)
  - Emergency overrides: `EMERGENCY_DISABLE_LOOP_BREAKER=1`, `EMERGENCY_DISABLE_BURNSTOP=1`
  - Optional external compression tools referenced by the skill: `rtk`, `context-mode`, `headroom`, `LLMLingua`.

### 6. `microsoft-security-and-sre` (v2.0.0)
- **What it solves:** Live incident chaos, alert fatigue, unverified production edits, and missing TDD discipline.
- **Components:** Skills `microsoft-security-and-apm`, `probity-tdd-enforcement`, `sre-incident-fire` · Agent `sre-incident-commander` · Command `/incident-start` · Script `skills/sre-incident-fire/scripts/burn_rate.py`.
- **When to use:** Running SRE FIRE incident response, calculating SLO burn rates, enforcing Probity TDD discipline, or packaging Microsoft/Azure APM configs.
- **Setup:**
  ```bash
  claude --plugin-dir ./plugins/microsoft-security-and-sre
  python plugins/microsoft-security-and-sre/skills/sre-incident-fire/scripts/burn_rate.py --slo 99.9 --window-days 30
  ```

### 7. `agent-testing-ladder` (v1.0.0)
- **What it solves:** Agents skipping/weakening tests or claiming completion without layered verification.
- **Components:** Skill `agent-testing-ladder` · Hook `hooks/hooks.json` -> `hooks/guard-test-edits.sh` (`PreToolUse`) · References `test-ladder.md`, `anti-rationalization.md`.
- **When to use:** Enforcing the 4-layer agent verification ladder and blocking unapproved edits to test files.
- **Setup:**
  ```bash
  chmod +x plugins/agent-testing-ladder/hooks/guard-test-edits.sh
  claude --plugin-dir ./plugins/agent-testing-ladder
  # Temporary override when intentionally updating tests:
  export ALLOW_TEST_MUTATION=1
  ```
  On Windows, requires Git Bash and `python3` on `PATH`.

### 8. `swarm` (v1.0.0)
- **What it solves:** Expensive single-context exploration and accidental edits to `.env` / `secrets.*`.
- **Components:** Skill `swarm` (`/swarm`) · Agents `scout` (read-only search/summarize), `verifier` (diff audit & test runner) · Hook `hooks/hooks.json` (inline Node `PreToolUse` `.env`/`secrets.*` guard).
- **When to use:** Running token-efficient parallel exploration and verification with `/swarm <goal>`.
- **Setup:**
  ```bash
  # Requires Node.js on PATH
  claude --plugin-dir ./plugins/swarm
  ```

### 9. `unified-security` (v1.0.0)
- **What it solves:** Fragmented security auditing, threat modeling, patch verification, and skill safety checks.
- **Components:** Skill `unified-security` · Agents `cross-unit-analyst`, `patch-author`, `skill-auditor`, `unit-reviewer`, `verifier-panel` · Commands `/audit`, `/check-skill`, `/threat-model` · Scripts `advise.js`, `plan-units.js`, `validate-findings.js`, `check-skill-safety.py` · 6 reference guides · Templates `findings.schema.json`, `SECURITY.template.md`, `THREAT-MODEL.template.md` · `mcp.json` (5 optional servers, all disabled by default).
- **When to use:** Multi-unit security audits, threat modeling, validated patch authoring, and scanning untrusted skills for safety issues.
- **Setup:**
  - Requires **Node.js**, **Python 3**, and **Git**.
  - Scan a skill directly: `python plugins/unified-security/scripts/check-skill-safety.py <path-to-skill>`
  - Optional MCP servers in `plugins/unified-security/mcp.json` (`cloudflare`, `cloudflare-casb`, `google-secops`, `google-scc`, `google-gti`) are all `"enabled": false` and require `uvx` plus provider OAuth/ADC/Bearer credentials to enable.
  - Claude Code compatible: `plugin.json` (`"skills": "./"`), `hooks/hooks.json` (`PostToolUse` running `validate-findings.js` on `findings.json`), and standard agent/skill tool names (`Read`, `Write`, `Grep`, `Glob`, `Bash`).

### 10. `genius-thinking`
- **What it solves:** Jumping straight to obvious/surface solutions on hard design, debugging, or strategy problems.
- **Components:** Skills `first-principles`, `thought-experiment`, `mental-simulation`, `inversion-and-analogy`, `anomaly-hunting` · Agent `skeptic` · Command `/genius`.
- **When to use:** Breaking down ambiguous problems, stress-testing assumptions, or hunting subtle failure modes.
- **Setup:**
  ```bash
  claude --plugin-dir ./plugins/genius-thinking
  ```

### 11. `project-memory`
- **What it solves:** Losing decisions, context, and handoff notes across long or compacted sessions.
- **Components:** Skills `remember`, `recall`, `handoff`, `consolidate-project-memory` · Hooks `hooks/hooks.json` (`SessionStart` -> `load-memory.js`, `PreCompact` -> `snapshot.js`).
- **When to use:** Persisting project decisions and resuming work seamlessly across sessions.
- **Setup:**
  ```bash
  # Requires Node.js on PATH
  claude --plugin-dir ./plugins/project-memory
  ```

### 12. `research`
- **What it solves:** Uncited guesses and shallow summaries during technical/literature research.
- **Components:** Skills `deep-research`, `literature-review`, `source-verification`, `ai-research-and-experimentation` · Agent `research-worker` · Command `/research`.
- **When to use:** Multi-source research, literature reviews, AI experimentation plans, and inline citation verification. *(Reuses `scientific-research-databases` and `scientific-research-agent` from core `skills/` and `agents/`.)*
- **Setup:**
  ```bash
  claude --plugin-dir ./plugins/research
  ```

---

## Slash Commands, Rules & Hooks

### Slash Commands (`.claude/commands/` — 11)
| Command | Purpose |
|---|---|
| `/audit-hooks` | Validate `.claude/settings.json` hooks via `eval_hooks_validator.py` |
| `/build` | Incremental vertical-slice implementation with verification |
| `/cfo-review` | 6-question executive financial review (`GREEN`/`YELLOW`/`RED`) |
| `/code-simplify` | Safe complexity reduction without changing behavior |
| `/orchestrate` | Multi-agent fan-out orchestration planning |
| `/plan` | Structured implementation planning before editing |
| `/review` | Five-axis PR/diff code review |
| `/ship` | Parallel pre-ship fan-out (`code-reviewer`, `security-auditor`, `test-engineer`, `web-performance-auditor`) |
| `/spec` | Draft `SPEC.md` contracts, edge cases, and acceptance criteria |
| `/test` | TDD and Playwright E2E testing workflow |
| `/webperf` | Core Web Vitals & runtime performance audit |

### Policy Rules (`.claude/rules/` — 4)
| Rule | Scope |
|---|---|
| `context-budget.md` | Global — keep working context < 40%, `/compact` ~50%, `/clear` between tasks |
| `docs-and-adr.md` | `**/*.md`, `docs/**`, `**/adr/**` |
| `security-baseline.md` | Code & CI files |
| `testing-and-verification.md` | Test files |

### Core Hook Scripts (`.claude/hooks/scripts/` — 5)
| Script | Lifecycle Event | Behavior |
|---|---|---|
| `pre_tool_security_guard.py` | `PreToolUse` | Blocks unsafe ops; fails open on internal parse errors (`EMERGENCY_DISABLE_GUARD=1` override) |
| `post_tool_format_verify.py` | `PostToolUse` | Lightweight post-edit formatting/verification check |
| `stop_verification_gate.py` | `Stop` | Honors `stop_hook_active: true` to prevent infinite Stop-hook loops |
| `subagent_lifecycle_logger.py` | `SubagentStart` / `SubagentStop` | Appends JSONL lifecycle logs to `.claude/hooks/logs/hooks-log.jsonl` |
| `eval_hooks_validator.py` | CLI / `/audit-hooks` | Audits `.claude/settings.json` against 34 known hook events |

---

## MCP Server Setup

Root [`.mcp.json`](./.mcp.json) defines 6 active MCP servers (canonical source of truth):
- **stdio (`npx`):** `playwright`, `context7`, `deepwiki`, `claude-code-ultimate-guide`
- **HTTP:** `vercel`, `openaiDeveloperDocs`

### Optional Recommended MCPs ([`mcp.recommended.json`](./mcp.recommended.json))
To keep idle tool schemas under the `< 40%` working context budget, copy **only** the entries you need from `mcp.recommended.json` into `.mcp.json` (pin `@latest` tags to exact versions in production):

| Category | Server | Transport | Auth | Pairs With |
|---|---|---|---|---|
| Coding / Docs | `serena`, `repomix` | stdio (`uvx` / `npx`) | None | `code-simplification`, `token-economizer-ops` |
| GitHub / CI | `github` | HTTP | OAuth / PAT | `code-reviewer`, `/review`, `devops-docker-cicd` |
| Databases | `neon`, `dbhub`, `duckdb` | HTTP / stdio | OAuth / DSN / Local | `postgres-and-neon-optimization`, `duckdb-analytics` |
| Browser / Perf | `chrome-devtools` | stdio (`npx`) | None | `web-performance-auditor`, `/webperf` |
| Cloud / Obs | `sentry`, `azure`, `terraform` | HTTP / stdio / docker | OAuth / Az CLI / None | `sentry-error-debugging`, `microsoft-security-and-sre`, `infrastructure-as-code` |
| Product / Design | `figma`, `linear`, `stripe` | HTTP | OAuth / Key | `figma-to-code-and-motion`, `product-strategist`, `stripe-integrations` |

### Sync MCP Across Claude Code, Codex & Antigravity
Because each harness uses a different path and HTTP schema (`.mcp.json` `"url"` vs Codex TOML `[mcp_servers.<name>]` vs Antigravity `.agents/mcp_config.json` `"serverUrl"`), run:
```bash
python scripts/sync_mcp.py --dry-run   # preview generated configs
python scripts/sync_mcp.py             # writes .agents/mcp_config.json & .codex/config.toml
```

---

## Validation & Maintenance

```bash
# 1. Validate all JSON, Python AST syntax, SKILL.md budgets, frontmatter, duplicates & refs
python scripts/validate_pack.py

# 2. Rebuild catalog.json after adding/renaming skills, agents, or plugins
python scripts/build_catalog.py

# 3. Audit .claude/settings.json hook events and matchers
python .claude/hooks/scripts/eval_hooks_validator.py .
```

To scaffold a new skill following the repository conventions:
```bash
python skills/02-ai-engineering/skill-creator/scripts/scaffold_skill.py --help
```

---

## Known Follow-Ups & Portability Notes

- **Standalone plugin `hooks.json` wiring:** `ralph-loop` and `adr-governance` ship hook scripts without a plugin-level `hooks/hooks.json`, and `token-economizer-ops` hooks are wired in root `.claude/settings.json`.
- **Windows notes:** `with_server_safe.py` and `plugins/swarm/hooks/hooks.json` are now Windows-safe. `.claude/settings.json` invokes `python3 ${CLAUDE_PROJECT_DIR}/...` (ensure `python3` resolves to real Python on Windows).
- **Cross-harness manifests:** `.claude/plugins/{antigravity,codex,cursor}-plugin.json` use repo-root-relative paths and can be placed at `.antigravity-plugin/`, `.codex-plugin/`, and `.cursor-plugin/` if distributing natively for those harnesses.
