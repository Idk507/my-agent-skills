---
name: rag-and-agent-evals
description: "Architect retrieval-augmented generation (RAG) pipelines with chunking, hybrid search, reranking, and quantitative eval harnesses. Do not use for static HTML sites."
domain: 02-ai-engineering
source: https://github.com/alirezarezvani/claude-skills
license: "MIT"
---
<!-- Attribution: Synthesized from alirezarezvani/claude-skills (https://github.com/alirezarezvani/claude-skills) | License: MIT -->
# Rag And Agent Evals

> **Source**: [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- Combine dense vector search with lexical (BM25) retrieval + cross-encoder reranking when exact IDs/terms matter.
- Track retrieval metrics (Recall@k, MRR, NDCG) separately from generation metrics (faithfulness, citation accuracy, refusal calibration).
- Maintain a versioned golden evaluation set covering easy, ambiguous, and out-of-scope queries.
