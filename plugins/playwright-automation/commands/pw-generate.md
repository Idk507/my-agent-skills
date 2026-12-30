---
name: pw-generate
description: Run planner -> generator pipeline from a feature spec or URL.
user-invocable-only: true
---
Delegate to `playwright-planner` to write `specs/<feature>.md`, then invoke `playwright-generator` to produce executable tests using strict role-first locators.
