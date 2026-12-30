---
name: sre-incident-fire
description: "Use during production incidents, SLO burn-rate alerts, on-call triage, and blameless postmortems (Google SRE + FIRE framework). Do NOT use multi-agent orchestration during live mitigation."
domain: 01-software-engineering
source: https://github.com/paulip114/sre-practice-skills
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from paulip114/sre-practice-skills (Apache-2.0) and FlorianBruniaux/claude-code-ultimate-guide FIRE framework -->
# SRE Incident Response (FIRE Framework) & Postmortems

## Rule #1: Single-Operator Discipline During Live Incidents
Avoid spawning parallel multi-agent swarms during active mitigation; keep one clear operator thread and reserve multi-agent analysis for post-incident reviews.

## FIRE Protocol
1. **F — First Response**: declare severity (`SEV1` = 15-min updates, `SEV2` = 30-min updates), assign IC / Comms / Ops roles, open live incident doc.
2. **I — Investigate**: isolate blast radius, correlate recent deploys/flags/config changes, inspect RED metrics & traces.
3. **R — Remediate**: prefer fastest safe rollback/flag-off over risky live patching. **Require explicit human approval before executing destructive/production commands.**
4. **E — Evaluate**: publish blameless 5-Whys postmortem within 48h with timeline, impact, contributing factors, and tracked preventive actions (owner + due date).

## Multi-Window SLO Burn-Rate Alerts
Use `python3 scripts/burn_rate.py --slo 99.9 --window-days 30` to calculate 1h/5m fast-burn and 6h/30m slow-burn thresholds.
