# Season 2: Metric Trust Auditor

Enterprises can run an agent demo in an afternoon, but they can't productionize one because nobody measured it. The same gap eats BI: three dashboards report three different revenues, the certified definition sits in a YAML nobody re-reads, and the number leadership quotes drifts from the query that produced it.

The Metric Trust Auditor closes that gap for the numbers a business runs on. You give it the certified metric definitions and the SQL the dashboards actually run. It returns a verdict for each metric: OK, DRIFTED, CONFLICTING, MISSING_CONTEXT, INJECTION_FLAG, or PII_LEAK, the mismatch computed in exact cents against the warehouse, the files it cited, a plain-English explanation, and a drafted repair for the drifted query.

What makes it auditable rather than another opinion: every number in its verdict is computed by ordinary code, not by a model. The model only does the work code cannot: deciding whether two differently-written queries mean the same thing, explaining why a definition drifted, drafting the fix.

## What ships each week

The agent's job never changes. Each week adds one property a real deployment review would ask for, in this order.

| Week | Folder | Property added | Deliverable |
|------|--------|----------------|-------------|
| W1 | [01-infra-evals](./01-infra-evals/) | Measured quality | 25-case benchmark with hand-labeled verdicts, scoring harness with a calibrated judge, CI regression gate, baseline runs local vs cloud |
| W2 | [02-grounding](./02-grounding/) | Cited answers | Retrieval over definitions and archived audits, configs chosen by measured quality |
| W3 | [03-reliability](./03-reliability/) | Survives failure | Crash recovery, approval gates, injected failures, published incident report |
| W4 | [04-governance](./04-governance/) | Auditable access | Unity Catalog grants, audit trail per verdict, guardrails enforced in CI |
| W5 | [05-economics](./05-economics/) | Priced and routed | Measured cost and throughput per tier, router policy, TCO sheet |
| W6 | [06-customer-ready](./06-customer-ready/) | Customer ready | Discovery doc, architecture deck, eval report, live demo |

## The reproducibility standard

Two rules, and they hold everywhere.

- Every published number comes from an archived run in a `results/` folder with its raw logs and the exact command that produced it. A number with no archived run does not exist, and it will not appear in any video, post, or document.
- The customer is hypothetical and labeled as such (a US regulated financial-services firm). Known limits of the platform (Databricks Free Edition: serverless only, no GPU serving, quota-capped) are stated wherever they shaped a result.

Scoring details, because they are part of the evidence: verdicts, flags, cent deltas, citations, and PII leaks are scored deterministically against the hand-labeled set. The LLM judge touches free text only; it comes from a different model family than the generator, and its agreement with 20 hand-labeled cases is published next to any judge score.

## Models and revision pins

Every model behind the system, with its exact revision, or an honest TBD. A TBD row means treat any number produced with it as provisional.

| Role | Model | Where it runs | Revision pin |
|------|-------|---------------|--------------|
| Generator | `nvidia/Qwen3.8-Flash-Next-FP4-Local` | DGX Spark (128GB), vLLM, MTP spec decode 4 tokens, fp8 kv cache, b12x MoE backend; concurrency 8 during eval runs | `3c1a551a78413644741ed0057952b51e4d9df940` (verified 2026-12-20, pinned by commit; endpoint bearer-token auth) |
| Judge (free text only) | Gemma 4 12B QAT (primary candidate); Gemma 3 12B-class instruct (comparison candidate) | M5 Pro MacBook (48GB) | TBD (pinned after 20-case calibration) |
| Embeddings | nomic-embed-text-v1.5 (leading candidate) | MacBook | TBD (pinned at W2 use) |
| Cloud baseline | TBD one small/fast-tier model | one cloud API, baselines and ~20% judge cross-check only | TBD (id + pricing verified at build) |
| Platform | Databricks (author's workspace, Free Edition terms; paid upgrade pre-approved if a needed capability is paywalled) | serverless | n/a |

## Status

Week 1 in progress. The plan of record for each week is the week folder's README; this page summarizes. Serving configs are documented in [serving/spark-vllm.md](./01-infra-evals/serving/spark-vllm.md). Superseded drafts from the season's planning phase live, read-only, in [archive/](../archive/).
