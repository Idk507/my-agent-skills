---
name: anomaly-hunting
description: "Treat the result that does not fit as the most valuable clue and run competing hypotheses to ground. Use for unexplained measurements, flaky behaviour, 'that should be impossible' bugs and surprising data."
---

# Anomaly Hunting

1. Record the anomaly exactly: expected, observed, how often, under what conditions.
2. Check the instrument first (stale build, wrong environment, wrong units, caching, clock).
3. Write at least three hypotheses that would each explain it, including "my model of the system is wrong".
4. For each, state a prediction that **differs** from the others, and run the cheapest discriminating test first.
5. Keep a ledger of hypothesis, test, result. Do not patch a symptom you cannot explain without saying so.
