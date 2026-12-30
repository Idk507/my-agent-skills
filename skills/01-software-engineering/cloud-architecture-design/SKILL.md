---
name: cloud-architecture-design
description: "Design or review AWS, Azure or GCP architecture with Well-Architected trade-offs, capacity estimates and diagrams. Use when choosing services, designing a new system or reviewing an existing one. For container manifests use k8s-and-cloud-architecture."
---

# Cloud Architecture Design

1. **Requirements first:** traffic (average and peak), data size and growth, latency and availability targets, RPO and RTO, compliance and region limits, budget, team skills.
2. **Estimate:** requests per second, storage, egress. Show the arithmetic.
3. **Offer 2 or 3 options** (for example serverless, containers, VMs) and recommend one. Prefer managed and boring.
4. **Review the pillars:** operational excellence, security, reliability, performance, cost, sustainability.
5. **Failure analysis:** lose an instance, a zone, a region, a dependency and a credential. State what happens in each.
6. **Deliver:** Mermaid diagram, service table with reasons, rough monthly cost with assumptions, ADR for the key choice.

Check current service limits and prices in official docs; do not quote them from memory.

| Need | AWS | Azure | GCP |
|---|---|---|---|
| Functions | Lambda | Functions | Cloud Run functions |
| Containers | ECS / EKS | Container Apps / AKS | Cloud Run / GKE |
| Relational | RDS / Aurora | Azure SQL / PostgreSQL | Cloud SQL / AlloyDB |
| Object storage | S3 | Blob Storage | Cloud Storage |
| Queue | SQS | Service Bus | Pub/Sub |
