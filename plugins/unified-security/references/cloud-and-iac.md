# Cloud, Kubernetes & IaC Security Reference

Load this module when auditing GCP, AWS, Azure, Kubernetes, or Terraform/Bicep/Packer infrastructure.

## Google Cloud (GCP)

- **IAM & PAM**: Flag overly broad primitive roles (`owner`, `editor`), wildcard bindings, long-lived service account keys instead of Workload Identity Federation, and missing Privileged Access Manager (PAM) approval gates.
- **GKE & Workloads**: Enforce private clusters, Workload Identity, restricted Pod Security Standards, network policies, and disabled legacy metadata endpoints.
- **Security Command Center (SCC) & SecOps**: Verify VPC Flow Logs, Cloud Audit Logs, and SCC exports feed detections; inspect Assured Workloads compliance boundaries when regulated data is present.
- **VPC, PSC & Agent Gateway**: Confirm Private Service Connect (PSC), HA VPN/Cloud Router egress restrictions, and explicit firewall rules rather than wide ingress ranges.

## Amazon Web Services (AWS)

- **IAM & Guardrails**: Avoid wildcard actions/resources and cross-account trust without External ID / condition keys; review SCPs and permissions boundaries.
- **Posture & Detection**: Prioritize GuardDuty attack sequences and Security Hub exposure findings; enforce read-only API calls during automated posture reviews.
- **DevSecOps & Supply Chain**: Ensure S3 buckets block public access, enforce KMS encryption, and scope AgentSpace / CI role permissions minimally.

## Microsoft Azure

- **Identity & Data**: Prefer Entra ID-only authentication and managed identities over static SQL `administratorLogin` passwords or shared keys.
- **Key Vault & AKS**: Verify soft delete, purge protection, RBAC mode, CSI Driver integration, private endpoints, Defender for Cloud/Containers, and signed-image admission checks (Azure Policy / Ratify).

## Terraform, Containers & Kubernetes

- **Secrets out of State**: On Terraform >= 1.11.0, prefer ephemeral resources and write-only attributes (`_wo` / `_wo_version`) alongside `sensitive = true` outputs.
- **Encryption & Exposure**: Enforce encryption at rest, TLS in transit, minimal ingress security groups, and non-root read-only container filesystems.
- **Kubernetes**: Disallow `privileged: true`, hostPID/hostNetwork, unpinned `:latest` tags, and default service-account token automounting where unused.
