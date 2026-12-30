---
name: adr-supersede
description: Supersede an existing accepted ADR bidirectionally.
user-invocable-only: true
---
Create the replacement ADR with `supersedes: ADR-XXXX`, update the old ADR with `status: superseded` and `superseded-by: ADR-YYYY`, lint with `--strict`, and regenerate the index.
