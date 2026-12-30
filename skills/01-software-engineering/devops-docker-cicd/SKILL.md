---
name: devops-docker-cicd
description: "Author multi-stage Dockerfiles, docker-compose stacks, GitHub Actions CI/CD, and rollback-safe deployment scripts. Do not use for prose editing."
domain: 01-software-engineering
source: https://github.com/Samarth0211/claude-skills-free
license: "MIT"
---
<!-- Attribution: Synthesized from Samarth0211/claude-skills-free (https://github.com/Samarth0211/claude-skills-free) | License: MIT -->
# Devops Docker Cicd

> **Source**: [Samarth0211/claude-skills-free](https://github.com/Samarth0211/claude-skills-free) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Use pinned, minimal base images in multi-stage builds; run as a non-root user.
- Layer dependencies before source code to maximize build cache hits.
- Pin GitHub Actions to commit SHAs; grant minimal `permissions:` block (`contents: read` default).
- Include health checks, graceful SIGTERM handling, and documented rollback commands.
