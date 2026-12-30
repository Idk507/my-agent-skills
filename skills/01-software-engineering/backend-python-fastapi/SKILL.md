---
name: backend-python-fastapi
description: "Build production Python 3.12+ and FastAPI services with Pydantic v2, async I/O, structured logging, and tests."
metadata:
  source: "https://github.com/skillcreatorai/Awesome-Agent-Skills"
---

# Backend Python FastAPI

Build production Python 3.12+ and FastAPI services with Pydantic v2, async I/O, structured logging, and tests.

## Workflow
1. Use strict type hints, Pydantic v2 validation, and dependency injection.
2. Implement explicit timeouts, retries with backoff, and structured exception handlers.
3. Package with uv/pyproject.toml and write async pytest suites.

## Guidelines
- Never block the async event loop with synchronous I/O.
