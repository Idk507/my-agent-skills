# Anti-Rationalization Table

Use these rebuttals whenever you are tempted to skip a test rung or weaken an assertion.

| Excuse | Required Response |
|---|---|
| "Tests are too slow / I'll add them later" | Run L1 + targeted L2/L3 now; unverified changes accumulate debt. |
| "The test failed because of a stale assertion" | Stop and explain why the contract changed; get explicit approval before editing the test. |
| "Mocks are simpler than a container/DB" | Prefer real/ephemeral instances for data & SQL/API contracts; isolate mocks to external billing/third-party side effects. |
| "I inspected the diff and it looks right" | Static inspection is not proof. Run the relevant command and report exit code and counts. |
| "I'll just skip E2E for this small change" | If the change touches a critical user flow, run the matching L4 journey or state explicitly why it is out of scope. |
