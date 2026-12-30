---
name: thought-experiment
description: "Einstein-style reasoning: push a system to extremes, change the observer's frame, and follow the logic until a contradiction or invariant appears. Use for design flaws, paradoxical bugs, race conditions, scaling questions and conceptual confusion."
---

# Thought Experiment

Imagine one concrete observer inside the system and ask what they actually see.

1. **Pick the observer:** a single request, byte, user, token or thread.
2. **Ride along.** Narrate each step from its point of view, including what it cannot know.
3. **Take limits.** Set each quantity to 0, 1 and infinity: no users, one item, a billion items, zero latency, clock skew of an hour.
4. **Change frames.** Retell the same events from the server, the client and the log. Where the stories disagree there is a hidden assumption (often "simultaneous" or "already updated").
5. **Name the invariant** that survives every frame and limit. Design around it.
6. **Cash it out:** turn any contradiction into a test or a reproduction. A thought experiment is a hypothesis until something runs.
