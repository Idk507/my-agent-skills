---
name: huggingface-ml-workflows
description: "Use Hugging Face CLI, dataset curation, SFT LLM training, model evaluation, GGUF conversion, and paper publishing. Do not use for basic web UI styling."
domain: 02-ai-engineering
source: https://github.com/huggingface/skills
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from huggingface/skills (https://github.com/huggingface/skills) | License: Apache-2.0 -->
# Huggingface Ml Workflows

> **Source**: [huggingface/skills](https://github.com/huggingface/skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Key Workflows
- **CLI (`hf-cli`)**: manage Hub repos, dataset uploads, model downloads with pinned revisions.
- **Training (`hf-llm-trainer`)**: verify dataset formatting, token lengths, LoRA/QLoRA config, and checkpoint eval before long GPU runs.
- **Evaluation (`hf_model_evaluation`)**: evaluate against reproducible benchmark suites; record seed, prompt template, and quantization settings.
- **Conversion**: test quantized GGUF outputs on representative prompts to catch quality regressions.
