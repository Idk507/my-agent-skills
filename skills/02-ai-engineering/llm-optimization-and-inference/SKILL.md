---
name: llm-optimization-and-inference
description: "Optimize LLM serving latency/throughput with quantization (W8A8/INT4/FP8), distillation, prefix caching, and batching."
metadata:
  source: "https://github.com/VoltAgent/claude-code-skills"
---

# LLM Optimization and Inference

Optimize LLM serving latency/throughput with quantization (W8A8/INT4/FP8), distillation, prefix caching, and batching.

## Workflow
1. Benchmark TTFT, TPOT, and VRAM utilization.
2. Compare quantization accuracy vs. speedup on the full evaluation harness.

## Guidelines
- Always re-validate task accuracy after quantization.
