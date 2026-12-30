---
name: observability-and-instrumentation
description: "Add structured logging, RED metrics, OpenTelemetry tracing, and symptom-based alerting. Do not use for static docs."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Observability And Instrumentation

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Emit structured JSON logs with correlation/trace IDs; scrub PII, tokens, and secrets.
- Instrument **RED** metrics (Rate, Errors, Duration) on every service boundary.
- Propagate OpenTelemetry trace context across HTTP/queue/DB calls.
- Alert on **user-facing symptoms** (latency SLO burn, error rate spikes), not noisy CPU blips.
