---
name: first-principles
description: "Rebuild a problem from verified facts and constraints instead of copying existing solutions. Use when the usual approach is too slow, costly or complex, when someone says 'that is just how it is done', or when asked to think from first principles. Not for routine tasks with a known good answer."
---

# First Principles

1. **State the goal as a physical or logical outcome**, without naming any solution. "Users see results in under 100 ms", not "add a cache".
2. **List every constraint and tag it:** `law` (physics, maths, protocol), `measured` (you have the number), `policy` (someone chose it), `habit` (nobody knows why). Only the first two are fixed.
3. **Compute the theoretical floor.** Bytes over bandwidth, round trips times latency, cost of raw materials. Compare with today's number. The gap is what design and habit cost.
4. **Rebuild upward** from the laws and measurements, adding a component only when a named requirement forces it.
5. **Explain the difference** from the existing design. Each difference is either an opportunity or a constraint you missed; find out which.

## Output
Constraint table, floor versus actual, the rebuilt design, and the single cheapest experiment that could prove it wrong.
