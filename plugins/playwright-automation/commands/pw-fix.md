---
name: pw-fix
description: Invoke playwright-healer on a failing spec while guarding against silent skips or weakened assertions.
user-invocable-only: true
---
Delegate to `playwright-healer` for the failing spec. Clearly distinguish **app bug** from **test/locator drift**.
