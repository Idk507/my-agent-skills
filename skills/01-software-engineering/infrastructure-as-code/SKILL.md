---
name: infrastructure-as-code
description: "Write and review Terraform or OpenTofu safely: modules, state, plan review and drift. Use for any infrastructure change expressed as code."
---

# Infrastructure as Code

- Remote state with locking and encryption; never commit state or `.tfvars` with secrets.
- Pin provider and module versions. Small modules with typed, validated inputs.
- `fmt`, `validate`, a policy/security scan, then `plan`.
- Read the plan for destroy and replace actions and list them to the user.
- **Never run `apply` or `destroy` without explicit approval.** Apply the reviewed plan file.
- Least-privilege IAM, private by default, tag for ownership and cost.
