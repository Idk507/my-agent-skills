---
name: gemini-api-and-live-dev
description: "Build applications with Gemini API, CLI, embeddings/RAG, and Live API streaming interactions. Do not use for legacy non-Gemini SDKs."
domain: 02-ai-engineering
source: https://github.com/google-gemini/gemini-skills
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from google-gemini/gemini-skills (https://github.com/google-gemini/gemini-skills) | License: Apache-2.0 -->
# Gemini Api And Live Dev

> **Source**: [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Coverage
- Select the smallest Gemini model tier that meets latency/accuracy requirements.
- Use native structured output schemas, function calling, and context caching where applicable.
- For embeddings & RAG, keep chunk boundaries aligned with semantic sections and evaluate retrieval recall before tuning prompts.
- For Live API WebRTC/WebSocket streams, handle barge-in interruptions and graceful reconnects.
