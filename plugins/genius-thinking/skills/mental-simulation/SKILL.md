---
name: mental-simulation
description: "Tesla-style practice: build and run the whole design in your head, step by step with real values, before writing code. Use before implementing state machines, pipelines, concurrency, protocols, migrations or anything costly to redo."
---

# Mental Simulation

1. **Write the parts and their state** (a small table). No code yet.
2. **Run it with real values** through the happy path, one tick at a time, updating the table.
3. **Run the hostile schedule:** crash between any two writes, duplicate message, reordering, timeout that succeeded anyway, two actors at once, empty input, full disk.
4. **Find the worn part:** which component saturates first as load grows, and at roughly what number.
5. **Revise and re-run** until a full pass changes nothing.
6. **Only then build**, and turn each hostile schedule into a test.

Stop simulating and prototype when the behaviour depends on a library or hardware you cannot predict.
