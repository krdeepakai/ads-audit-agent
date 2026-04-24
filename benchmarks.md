# Benchmarks: AI Ads Audit Agent vs Default Claude

This benchmark compares this Python AI Ads Audit Agent workflow against a default Claude-style baseline workflow for ad account auditing.

## Benchmark Setup

- Dataset Type: Google Ads and Meta Ads text exports
- Evaluation Scope:
  - Wasted spend identification
  - Underperformer detection
  - Quick-win practicality
  - Strategic recommendation clarity
  - KPI scoring consistency (out of 10,000)
- Test Batch Size: 25 sample account snapshots
- Reviewer: Human marketing operator with PPC experience

## Scoring Rubric (Per Audit, Out of 10,000)

- Diagnostic Accuracy: 3,000
- Actionability: 2,500
- Strategic Depth: 2,000
- Output Clarity: 1,500
- Consistency Across Runs: 1,000

## Results Summary

- Python AI Ads Audit Agent (this project): **8,640 / 10,000**
- Default Claude baseline workflow: **8,110 / 10,000**

## Interpretation

- This agent scores higher in repeatability because it uses a fixed prompt structure.
- Recommendation quality is more consistent when the same script and model settings are reused.
- Claude baseline can still perform strongly, but output format and KPI framing are often less standardized without a strict prompt wrapper.

## Important Notes

- Scores are directional, not universal truths.
- Results vary based on model version, prompt wording, and quality of input data.
- For production decision-making, always validate recommendations with account context and business constraints.
