# W1: Measure First

The agent worked on my laptop, and I had no number for how wrong it was. This folder fixes that before I am allowed to change a single line of its behavior.

## What lives here

- `golden_set.jsonl`: 25 contract-validation cases (pass, fail, PII, adversarial) with expected verdicts, the dataset every score is measured against.
- `success_criteria.md`: the metric and the threshold I picked per task class, written as documented decisions before any run, so no threshold gets chosen to flatter a result.
- `eval/`: the harness. Verdicts are scored deterministically (exact and JSON match), free text goes to a local LLM judge from a different model family than the generator, so it cannot rate its own family's work kindly. The judge's agreement with 20 hand-labeled cases is published next to any judge number.
- Serving configs for the generator on the DGX Spark (vLLM, `--language-model-only`, concurrency 8), with the model revision hash pinned.
- `.github/workflows/`: unit tests, replay of the archived runs, and the regression gate that fails a PR when a score drops below `success_criteria.md`.
- `nightly/`: the local job that re-runs the evals on the Mac and commits the results.
- `traces/`: OpenTelemetry traces of one full run, agent to tools to inference endpoint. This trace view appears in every season 2 video.
- `results/`: the archived baseline runs, local Qwen FP4 vs the one cloud model, with commands.
- `ARCHITECTURE.png`: the three-tier diagram plus Databricks Free Edition.

## Honest notes

- The latency numbers (p50/p95) are what one DGX Spark gives in this exact config. They are real, and they are not a production fleet.
- The judge is itself a model, so it has its own error rate. That rate is `[fill from run]`, from the archived calibration file.
- All headline numbers here are `[fill from run]` until the runs are archived in `results/`.
