# W1: Measured Quality

Before any change to the agent's behavior, the system of record for how correct it is: a fixed 25-case benchmark with hand-labeled verdicts, deterministic scoring, a calibrated judge, and archived baseline runs. No tuning happens before this folder has numbers in it.

The agent under test audits certified metric definitions against the SQL dashboards actually run, on a seeded Databricks warehouse. Its verdict record (enum verdict, exact cent delta, flags, cited sources, explanation, repair draft) is defined in `agent_spec.md` before any case is authored.

## What lives here

- `agent_spec.md`: the input and verdict contract, which fields are scored deterministically and which by the judge. Written first; cases and harness both hang from it.
- `fixture/`: the seed warehouse, definitions YAML, and dashboard SQL bundles. The same rows exist as a local DuckDB mirror so every expected cent delta is computed at authoring time, not argued later.
- `golden_set.jsonl`: 25 cases across five families (clean, drifted, missing-context refusal, prompt injection in metadata, PII in definitions) with expected verdicts, flags, and cent deltas.
- `success_criteria.md`: the metric and threshold per task class (verdict accuracy, cent-exactness, refusal correctness, injection-block rate, PII-block rate, free-text quality floor, p95 latency budget), written as documented decisions before any run, so no threshold gets chosen to flatter a result.
- `eval/`: the harness. Verdicts, flags, cent deltas, citations, and forbidden PII strings are scored deterministically; explanation and repair drafts go to a local LLM judge from a different model family than the generator, avoiding self-preference bias. The judge's agreement with 20 hand-labeled cases is published next to any judge number.
- `serving/spark-vllm.md`: the generator's exact launch command on the DGX Spark, model revision pinned, reproduce steps verified.
- `.github/workflows/`: unit tests, replay of the archived runs, and the regression gate that fails a PR when a score drops below `success_criteria.md`.
- `nightly/`: the local job that re-runs the evals on the Mac and commits the results.
- `traces/`: OpenTelemetry traces of one full run, agent to warehouse to inference endpoint. The trace view appears in every season 2 video.
- `results/`: the archived baseline runs, local Qwen FP4 vs the one cloud model, with commands.
- `hypothetical-customer.md`: the one-page labeled hypothetical (US regulated financial services) the audit reports are written for.
- `databricks-probe.md`: what this workspace empirically does and does not expose (Genie Agents, metric views, MCP endpoints), documented before anything claims it.

## Honest notes

- The latency numbers (p50/p95) are what one DGX Spark gives in this exact config. They are real, and they are not a production fleet.
- The judge is itself a model, so it has its own error rate. That rate is `[fill from run]`, from the archived calibration file.
- All headline numbers here are `[fill from run]` until the runs are archived in `results/`.
- The seeded warehouse is a fixture with known planted errors, not a customer's data. The customer is hypothetical and labeled.
