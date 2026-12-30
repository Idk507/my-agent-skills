---
name: k8s-and-cloud-architecture
description: "Generate hardened Kubernetes manifests, backend architecture patterns, and scalable microservice designs. Do not use for simple static sites."
domain: 01-software-engineering
source: https://github.com/rmyndharis/antigravity-skills
license: "MIT"
---
<!-- Attribution: Synthesized from rmyndharis/antigravity-skills (https://github.com/rmyndharis/antigravity-skills) | License: MIT -->
# K8S And Cloud Architecture

> **Source**: [rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Hardening Defaults
- Set explicit CPU/memory `requests` and `limits`, `readinessProbe`, `livenessProbe`, and `PodDisruptionBudget`.
- Enforce `securityContext`: `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, drop `ALL` capabilities.
- Define least-privilege RBAC and NetworkPolicies denying unexpected egress/ingress.
