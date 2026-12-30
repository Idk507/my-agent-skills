---
name: ml-modeling-and-feature-engineering
description: "Build leak-free ML pipelines with strong baselines, cross-validation, calibration, and SHAP interpretability."
metadata:
  source: "https://github.com/alirezarezvani/claude-skills"
---

# ML Modeling and Feature Engineering

Build leak-free ML pipelines with strong baselines, cross-validation, calibration, and SHAP interpretability.

## Workflow
1. Start with a simple baseline and proper CV split (Stratified, TimeSeries, Group).
2. Keep feature engineering inside fit/transform pipelines and report business metrics.

## Guidelines
- Never leak validation statistics into preprocessing.
