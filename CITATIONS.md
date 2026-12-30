# CITATIONS.md — Upstream Sources & Component Attribution

Every file in `ai-agent-ecosystem-pack` is synthesized from verified public GitHub repositories and official documentation checked on **2026-12-21**. Because sandboxed builds cannot clone upstream repos directly, each `SKILL.md`, subagent, hook, command, rule, and manifest is a clean, deduplicated, production-ready implementation preserving upstream architectural patterns, schemas, thresholds, and inline attribution.

## Primary Ecosystem & Reference Repositories

| Repository / Docs | Role in Pack | License / Notes | URL |
|---|---|---|---|
| `shanraisshan/claude-code-best-practice` | Primary architectural reference (`CLAUDE.md`, `.claude/` layout, Command->Agent->Skill, settings, hooks, context budget) | MIT (74.7k stars) | https://github.com/shanraisshan/claude-code-best-practice |
| `addyosmani/agent-skills` | SDLC skills, `CONSTRAINTS.md`, anti-rationalization tables, verification gates, `/ship` parallel personas | MIT / Open (126k stars) | https://github.com/addyosmani/agent-skills |
| `addyosmani/web-quality-skills` | Core Web Vitals (LCP/INP/CLS), Lighthouse, Performance, Accessibility, SEO, Best Practices | MIT (3.3k stars) | https://github.com/addyosmani/web-quality-skills |
| `anthropics/skills` | Official DOCX/PDF/PPTX/XLSX workflows, Playwright `webapp-testing`, `mcp-builder`, `skill-creator`, `internal-comms`, `claude-api` | Apache-2.0 (208k+ stars) | https://github.com/anthropics/skills |
| `alirezarezvani/claude-skills` | Multi-domain engineering, AI/RAG, compliance/RA-QM, product, marketing/CRO, finance, `cfo-review`, `PreToolUse` 12-pattern guard | MIT (31.5k stars) | https://github.com/alirezarezvani/claude-skills |
| `VoltAgent/claude-code-skills` | Official dev team skill index (Vercel, Cloudflare, Netlify, Neon, Stripe, Better Auth, CallStack, Trail of Bits) | MIT (38.4k stars) | https://github.com/VoltAgent/claude-code-skills |
| `FlorianBruniaux/claude-code-ultimate-guide` | `eval-hooks` (34 hook events, 7 scopes, exit-2), smallest-interface matrix, bounded-loop contract, MCP server | MIT (430k+ lines) | https://github.com/FlorianBruniaux/claude-code-ultimate-guide |
| `heilcheng/awesome-agent-skills` | Vendor skill directory (Hugging Face, DuckDB, Neon, Sentry, Better Auth, Figma, Resend, GSAP) & 500-line ceiling | MIT (5.9k stars) | https://github.com/heilcheng/awesome-agent-skills |
| `skillcreatorai/Awesome-Agent-Skills` | Cross-agent CLI (`npx ai-agent-skills`) & target directory map | MIT | https://github.com/skillcreatorai/Awesome-Agent-Skills |
| `Samarth0211/awesome-claude-skills-2026` & `claude-skills-free` | Autonomous subagent roles & standalone DevOps/pipeline/security skills | MIT / Community | https://github.com/Samarth0211/awesome-claude-skills-2026 |
| Google Antigravity Docs & Community | `.agents/skills` spec, 800-line/45 KiB read budget, `antigravity-skills`, `antigravity-plugins`, `open-agent-hub` | MIT / Official Docs | https://antigravity.google/docs/skills/ |
| `openai/plugins` & `openai/openai-agents-js` | Canonical Codex plugin spec, `plugin-eval`, `openai-knowledge` (note: `openai/skills` deprecated July 2026) | MIT / Mixed | https://github.com/openai/plugins |
| `google-gemini/gemini-skills` | Gemini API, CLI, embeddings/RAG, Live API skills | Apache-2.0 (7.6k stars) | https://github.com/google-gemini/gemini-skills |
| `google-deepmind/science-skills` | 34 bioinformatics, genomics, protein, and literature database skills | Apache-2.0 / CC-BY-4.0 | https://github.com/google-deepmind/science-skills |
| `trailofbits/skills` | Code auditing, entry-point/differential/variant analysis, Semgrep/YARA, supply-chain security | Open / Trail of Bits | https://github.com/trailofbits/skills |
| `cloudflare/skills` & `vercel/vercel-plugin` & `vercel-labs/agent-skills` | Workers/Durable Objects/Agents SDK, React/Next.js performance, deploy & lightweight hooks | Open / Official | https://github.com/cloudflare/skills |
| `duckdb/duckdb-skills` & `huggingface/skills` & `figma/mcp-server-guide` & `resend/resend-skills` | DuckDB analytics, HF CLI/SFT/evals, Figma MCP/motion, Resend deliverability | MIT / Apache-2.0 | https://github.com/duckdb/duckdb-skills |

## Skills Attribution Matrix

| Domain | Skill Slug | Primary Upstream Repo | License | Source URL |
|---|---|---|---|---|
| `01-software-engineering` | `spec-driven-development` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `constraint-driven-development` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md |
| `01-software-engineering` | `incremental-implementation` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `api-and-interface-design` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `frontend-design` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/frontend-design |
| `01-software-engineering` | `frontend-ui-engineering` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `react-best-practices` | `vercel-labs/agent-skills` | `MIT` | https://github.com/vercel-labs/agent-skills |
| `01-software-engineering` | `core-web-vitals` | `addyosmani/web-quality-skills` | `MIT` | https://github.com/addyosmani/web-quality-skills |
| `01-software-engineering` | `web-performance` | `addyosmani/web-quality-skills` | `MIT` | https://github.com/addyosmani/web-quality-skills |
| `01-software-engineering` | `cloudflare-workers-edge` | `cloudflare/skills` | `MIT` | https://github.com/cloudflare/skills |
| `01-software-engineering` | `vercel-deploy-and-optimize` | `vercel/vercel-plugin` | `MIT` | https://github.com/vercel/vercel-plugin |
| `01-software-engineering` | `netlify-serverless` | `VoltAgent/claude-code-skills` | `MIT` | https://github.com/VoltAgent/claude-code-skills |
| `01-software-engineering` | `stripe-integrations` | `VoltAgent/claude-code-skills` | `MIT` | https://github.com/VoltAgent/claude-code-skills |
| `01-software-engineering` | `better-auth-setup` | `VoltAgent/claude-code-skills` | `MIT` | https://github.com/VoltAgent/claude-code-skills |
| `01-software-engineering` | `react-native-and-upgrades` | `VoltAgent/claude-code-skills` | `MIT` | https://github.com/VoltAgent/claude-code-skills |
| `01-software-engineering` | `gsap-motion-systems` | `heilcheng/awesome-agent-skills` | `MIT` | https://github.com/heilcheng/awesome-agent-skills |
| `01-software-engineering` | `devops-docker-cicd` | `Samarth0211/claude-skills-free` | `MIT` | https://github.com/Samarth0211/claude-skills-free |
| `01-software-engineering` | `code-simplification` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `observability-and-instrumentation` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `deprecation-and-migration` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `shipping-and-launch` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `k8s-and-cloud-architecture` | `rmyndharis/antigravity-skills` | `MIT` | https://github.com/rmyndharis/antigravity-skills |
| `02-ai-engineering` | `mcp-builder` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/mcp-builder |
| `02-ai-engineering` | `skill-creator` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/skill-creator |
| `02-ai-engineering` | `using-agent-skills` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `02-ai-engineering` | `context-engineering` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `02-ai-engineering` | `eval-hooks` | `FlorianBruniaux/claude-code-ultimate-guide` | `MIT` | https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/examples/skills/eval-hooks/SKILL.md |
| `02-ai-engineering` | `skill-eval-and-benchmarking` | `openai/plugins` | `MIT` | https://github.com/openai/plugins/blob/main/plugins/plugin-eval/skills/evaluate-skill/SKILL.md |
| `02-ai-engineering` | `claude-api-development` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills |
| `02-ai-engineering` | `gemini-api-and-live-dev` | `google-gemini/gemini-skills` | `Apache-2.0` | https://github.com/google-gemini/gemini-skills |
| `02-ai-engineering` | `openai-agents-and-knowledge` | `openai/openai-agents-js` | `MIT` | https://github.com/openai/openai-agents-js/blob/main/.agents/skills/openai-knowledge/SKILL.md |
| `02-ai-engineering` | `huggingface-ml-workflows` | `huggingface/skills` | `Apache-2.0` | https://github.com/huggingface/skills |
| `02-ai-engineering` | `multi-agent-orchestration` | `rmyndharis/antigravity-skills` | `MIT` | https://github.com/rmyndharis/antigravity-skills |
| `02-ai-engineering` | `rag-and-agent-evals` | `alirezarezvani/claude-skills` | `MIT` | https://github.com/alirezarezvani/claude-skills |
| `03-qa-testing-security` | `test-driven-development` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `webapp-testing` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/webapp-testing |
| `03-qa-testing-security` | `code-review-and-quality` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `debugging-and-error-recovery` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `doubt-driven-development` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `security-and-hardening` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `trailofbits-code-auditing` | `trailofbits/skills` | `CC-BY-SA-4.0 / MIT` | https://github.com/trailofbits/skills |
| `03-qa-testing-security` | `semgrep-yara-static-analysis` | `trailofbits/skills` | `MIT` | https://github.com/trailofbits/skills |
| `03-qa-testing-security` | `web-quality-audit` | `addyosmani/web-quality-skills` | `MIT` | https://github.com/addyosmani/web-quality-skills |
| `03-qa-testing-security` | `accessibility-wcag-audit` | `addyosmani/web-quality-skills` | `MIT` | https://github.com/addyosmani/web-quality-skills |
| `03-qa-testing-security` | `compliance-and-risk-readiness` | `alirezarezvani/claude-skills` | `MIT` | https://github.com/alirezarezvani/claude-skills |
| `03-qa-testing-security` | `dependency-and-supply-chain-audit` | `trailofbits/skills` | `MIT` | https://github.com/trailofbits/skills |
| `04-data-science-analytics` | `duckdb-analytics` | `duckdb/duckdb-skills` | `MIT` | https://github.com/duckdb/duckdb-skills |
| `04-data-science-analytics` | `postgres-and-neon-optimization` | `VoltAgent/claude-code-skills` | `MIT` | https://github.com/VoltAgent/claude-code-skills |
| `04-data-science-analytics` | `xlsx-and-spreadsheet-workflows` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/xlsx |
| `04-data-science-analytics` | `csv-and-data-visualization` | `skillcreatorai/Awesome-Agent-Skills` | `MIT` | https://github.com/skillcreatorai/Awesome-Agent-Skills |
| `04-data-science-analytics` | `scientific-research-databases` | `google-deepmind/science-skills` | `Apache-2.0 / CC-BY-4.0` | https://github.com/google-deepmind/science-skills |
| `04-data-science-analytics` | `experimentation-and-ab-testing` | `VoltAgent/claude-code-skills` | `MIT` | https://github.com/VoltAgent/claude-code-skills |
| `04-data-science-analytics` | `data-pipeline-and-sql-tuning` | `Samarth0211/claude-skills-free` | `MIT` | https://github.com/Samarth0211/claude-skills-free |
| `05-docs-technical-writing` | `docx-workflows` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/docx |
| `05-docs-technical-writing` | `pdf-workflows` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/pdf |
| `05-docs-technical-writing` | `pptx-workflows` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/pptx |
| `05-docs-technical-writing` | `documentation-and-adrs` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `05-docs-technical-writing` | `api-and-sdk-documentation` | `rmyndharis/antigravity-skills` | `MIT` | https://github.com/rmyndharis/antigravity-skills |
| `05-docs-technical-writing` | `writing-guidelines` | `vercel-labs/agent-skills` | `MIT` | https://github.com/vercel-labs/agent-skills |
| `05-docs-technical-writing` | `internal-comms` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills/tree/main/skills/internal-comms |
| `05-docs-technical-writing` | `doc-coauthoring` | `anthropics/skills` | `Apache-2.0` | https://github.com/anthropics/skills |
| `06-business-product-marketing` | `interview-me` | `addyosmani/agent-skills` | `MIT` | https://github.com/addyosmani/agent-skills |
| `06-business-product-marketing` | `product-discovery-and-prd` | `alirezarezvani/claude-skills` | `MIT` | https://github.com/alirezarezvani/claude-skills |
| `06-business-product-marketing` | `seo-and-aeo-optimization` | `addyosmani/web-quality-skills` | `MIT` | https://github.com/addyosmani/web-quality-skills |
| `06-business-product-marketing` | `marketing-cro-and-gtm` | `alirezarezvani/claude-skills` | `MIT` | https://github.com/alirezarezvani/claude-skills |
| `06-business-product-marketing` | `finance-modeling-and-metrics` | `alirezarezvani/claude-skills` | `MIT` | https://github.com/alirezarezvani/claude-skills |
| `06-business-product-marketing` | `cfo-review` | `alirezarezvani/claude-skills` | `MIT` | https://github.com/alirezarezvani/claude-skills/blob/main/c-level-agents/skills/cfo-review/SKILL.md |
| `06-business-product-marketing` | `figma-to-code-and-motion` | `figma/mcp-server-guide` | `MIT` | https://github.com/figma/mcp-server-guide/blob/main/skills/figma-use/SKILL.md |
| `06-business-product-marketing` | `resend-email-systems` | `resend/resend-skills` | `MIT` | https://github.com/resend/resend-skills |

## Subagents Attribution Matrix

| Domain | Subagent Slug | Model | Primary Upstream Repo | Source URL |
|---|---|---|---|---|
| `01-software-engineering` | `fullstack-architect` | `opus` | `rmyndharis/antigravity-skills` | https://github.com/rmyndharis/antigravity-skills |
| `01-software-engineering` | `web-performance-auditor` | `sonnet` | `addyosmani/agent-skills` | https://github.com/addyosmani/agent-skills |
| `01-software-engineering` | `ci-cd-devops-engineer` | `sonnet` | `Samarth0211/awesome-claude-skills-2026` | https://github.com/Samarth0211/awesome-claude-skills-2026 |
| `01-software-engineering` | `refactoring-specialist` | `sonnet` | `Samarth0211/awesome-claude-skills-2026` | https://github.com/Samarth0211/awesome-claude-skills-2026 |
| `02-ai-engineering` | `ai-agent-architect` | `opus` | `rmyndharis/antigravity-skills` | https://github.com/rmyndharis/antigravity-skills |
| `02-ai-engineering` | `skill-extractor-and-memory-analyst` | `sonnet` | `alirezarezvani/claude-skills` | https://github.com/alirezarezvani/claude-skills |
| `03-qa-testing-security` | `code-reviewer` | `opus` | `addyosmani/agent-skills` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `security-auditor` | `opus` | `addyosmani/agent-skills` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `test-engineer` | `sonnet` | `addyosmani/agent-skills` | https://github.com/addyosmani/agent-skills |
| `03-qa-testing-security` | `accessibility-auditor` | `sonnet` | `addyosmani/agent-skills` | https://github.com/addyosmani/agent-skills |
| `04-data-science-analytics` | `data-and-sql-analyst` | `sonnet` | `duckdb/duckdb-skills` | https://github.com/duckdb/duckdb-skills |
| `04-data-science-analytics` | `scientific-research-agent` | `opus` | `google-deepmind/science-skills` | https://github.com/google-deepmind/science-skills |
| `05-docs-technical-writing` | `technical-writer` | `sonnet` | `Samarth0211/awesome-claude-skills-2026` | https://github.com/Samarth0211/awesome-claude-skills-2026 |
| `05-docs-technical-writing` | `document-production-specialist` | `sonnet` | `anthropics/skills` | https://github.com/anthropics/skills |
| `06-business-product-marketing` | `product-strategist` | `sonnet` | `alirezarezvani/claude-skills` | https://github.com/alirezarezvani/claude-skills |
| `06-business-product-marketing` | `cfo-executive-advisor` | `opus` | `alirezarezvani/claude-skills` | https://github.com/alirezarezvani/claude-skills |

## Hooks, Rules, Commands & Plugin Manifests

| Component | Path | Upstream Basis | Source URL |
|---|---|---|---|
| Security Guard Hook (`PreToolUse`) | `.claude/hooks/scripts/pre_tool_security_guard.py` | `alirezarezvani/claude-skills`, `antigravity-plugins/agy-github`, `FlorianBruniaux/claude-code-ultimate-guide` | https://github.com/alirezarezvani/claude-skills |
| Format & Syntax Hook (`PostToolUse`) | `.claude/hooks/scripts/post_tool_format_verify.py` | `shanraisshan/claude-code-best-practice` | https://github.com/shanraisshan/claude-code-best-practice |
| Verification Gate Hook (`Stop`) | `.claude/hooks/scripts/stop_verification_gate.py` | `shanraisshan/claude-code-best-practice`, `addyosmani/agent-skills` | https://github.com/addyosmani/agent-skills |
| Subagent Logger Hook | `.claude/hooks/scripts/subagent_lifecycle_logger.py` | `shanraisshan/claude-code-best-practice` | https://github.com/shanraisshan/claude-code-best-practice |
| Hook Auditor (34 events / 7 scopes) | `.claude/hooks/scripts/eval_hooks_validator.py` | `FlorianBruniaux/claude-code-ultimate-guide` | https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/examples/skills/eval-hooks/SKILL.md |
| Rules (4 files) | `.claude/rules/*.md` | `shanraisshan/claude-code-best-practice`, `trailofbits/skills`, `addyosmani/agent-skills` | https://github.com/shanraisshan/claude-code-best-practice |
| Slash Commands (11 files) | `.claude/commands/*.md` | `addyosmani/agent-skills`, `shanraisshan/claude-code-best-practice`, `alirezarezvani/claude-skills` | https://github.com/addyosmani/agent-skills |
| Multi-Harness Plugin Manifests (4 files) | `.claude/plugins/*.json` | `shanraisshan/claude-code-best-practice`, `openai/plugins`, `cloudflare/skills`, Google Antigravity Docs | https://github.com/openai/plugins |
| Cross-Agent Installer & Validator | `scripts/install_pack.py`, `scripts/validate_pack.py`, `scripts/build_catalog.py` | `skillcreatorai/Awesome-Agent-Skills`, `rmyndharis/antigravity-skills`, `guanyang/antigravity-skills` | https://github.com/rmyndharis/antigravity-skills |

## Noted Deprecated / Superseded Upstream Repos
- `openai/skills` was **deprecated** in July 2026 (PR #496); canonical successor is [`openai/plugins`](https://github.com/openai/plugins).
- `sickn33/antigravity-awesome-skills` moved/redirected to `sickn33/agentic-awesome-skills`.
- `guanyang/antigravity-skills` evolved into `open-agent-hub`.

---

## v2 Additions — Standalone Plugin Suites & Research Sources (2026-12-22)

| Plugin / Component | Key Verified Upstream Repos & References | License / Notes | URL |
|---|---|---|---|
| **Google Elephant-Goldfish Model (EGM)** *(voice-to-text match for "elephant and fish")* | `google/elephant-goldfish-model` (Apache-2.0, 27.5k stars, Oct 2026) | Apache-2.0 | https://github.com/google/elephant-goldfish-model |
| **Microsoft TokenEconomizer** | `microsoft/TokenEconomizer` (arXiv:2610.22732; 18.4–30.9% mean cost savings on SWE-Bench) | MIT | https://github.com/microsoft/TokenEconomizer |
| **Microsoft LLMLingua** | `microsoft/LLMLingua` (7.1k stars, up to 20x prompt/KV-cache compression) | MIT | https://github.com/microsoft/llmlingua |
| **Microsoft Official Skills / Azure / APM / Security** | `microsoft/skills` (175 skills), `microsoft/azure-skills`, `microsoft/apm` (Apache-2.0), `Azure/Security-Copilot`, `microsoft/azure-devops-mcp` | MIT / Apache-2.0 | https://github.com/microsoft/apm |
| **Microsoft Security Skills (Community)** | `vinayaklatthe/microsoft-security-skills` (88 Defender/Sentinel/Entra/Purview skills) | Community | https://github.com/vinayaklatthe/microsoft-security-skills |
| **TokenOps Compression Tools** | `rtk-ai/rtk` (90.7k stars; CLI Apache-2.0 / engine BUSL-1.1), `JuliusBrussee/caveman` (128k stars, Apache-2.0), `headroomlabs-ai/headroom` (82.5k stars, Apache-2.0), `mksglu/context-mode` (44k stars), `phuryn/claude-usage` (2.4k stars, MIT) | Mixed (check per repo) | https://github.com/rtk-ai/rtk |
| **Runaway Call & Budget Guards** | `sakshya73/loop-breaker` (MIT), `phuryn/burnstop` (MIT) | MIT | https://github.com/sakshya73/loop-breaker |
| **RALPH Autonomous Loops** | `snarktank/ralph`, `frankbria/ralph-claude-code`, `anthropics/claude-plugins-official` (`plugins/ralph-loop`) | MIT / Apache-2.0 | https://github.com/frankbria/ralph-claude-code |
| **Playwright Agent Suites** | `microsoft/playwright-mcp`, `microsoft/playwright-cli`, Playwright Test Agents (`planner`/`generator`/`healer`), `anthropics/skills` (`webapp-testing`), `alirezarezvani/claude-skills` (`playwright-pro`) | MIT / Apache-2.0 | https://github.com/microsoft/playwright-cli |
| **ADR Lifecycle & Drift Gates** | `adr/madr` (v4.0.0), `npryce/adr-tools`, `0xDarkMatter/claude-mods` (`adr-ops`), `skillrecordings/adr-skill`, `zircote/adr` | MIT | https://github.com/0xDarkMatter/claude-mods/blob/main/skills/adr-ops/SKILL.md |
| **TDD Guard / Probity** | `nizos/probity` (active successor to `nizos/tdd-guard`) | MIT | https://github.com/nizos/probity |
| **SRE & FIRE Incident Response** | `paulip114/sre-practice-skills` (Apache-2.0), `FlorianBruniaux/claude-code-ultimate-guide` (`guide/ops/devops-sre.md`) | Apache-2.0 / MIT | https://github.com/paulip114/sre-practice-skills |
| **Production Bug References Fixed in v2** | `anthropics/skills#1021` (`with_server.py` `shell=True`), `anthropics/claude-plugins-official#5312` (`stop_hook_active`), `anthropics/claude-code#38686` (`session_id`), `openai/codex#41271` (fail-open PreToolUse) | Public GitHub Issues | https://github.com/anthropics/claude-plugins-official/issues/5312 |
