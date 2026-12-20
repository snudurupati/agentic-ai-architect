# Data Contract Validator

A production-style AI agent that validates data contracts for a US regulated financial-services customer (hypothetical, labeled as such in every artifact), engineered to enterprise requirements on NVIDIA DGX Spark, Apple silicon, and Databricks serverless. This repository is its engineering record: what was measured, how, with what, and what broke.

![Season 2 brochure](./SEASON2-BROCHURE.png)

## The problem this builds against

Enterprises can run an agent demo in an afternoon and still cannot put one in front of a customer a year later. The blocker is not capability, it is evidence. Nobody can show, with numbers, how often the agent is right, what it does when a tool times out mid-request, who audited what it read, and what each request costs at three different compute tiers. Each week of this season produces one piece of that evidence for a data contract validation agent, with the code, the runs, and the commands behind every figure.

## What ships each week

The agent itself never gets rebuilt. Each week adds one property it has to survive, in the order a real deployment review would demand them.

| Week | Folder | Property added | Deliverable |
|------|--------|----------------|-------------|
| W1 | [01-infra-evals](./01-infra-evals/) | Measured quality | 25-case benchmark, scoring harness with a calibrated judge, CI regression gate, baseline runs local vs cloud |
| W2 | [02-retrieval-evals](./02-retrieval-evals/) | Grounded answers | Head-to-head retrieval configs on identical queries, managed index vs local, customer-readable report |
| W3 | [03-reliability-mcp](./03-reliability-mcp/) | Survives failure | Crash recovery, approval gates, injected failure modes, a published incident report |
| W4 | [04-governance](./04-governance/) | Auditable access | Catalog grants, gateway audit log, scoped tool access, guardrails enforced in CI |
| W5 | [05-economics](./05-economics/) | Priced and routed | Measured cost and throughput per compute tier, request router, TCO sheet |
| W6 | [06-presales](./06-presales/) | Customer ready | Discovery doc, architecture review deck, eval report, live demo |

## Reproducibility standard

The repo is the record of the measurements, not a description of them.

- Every published number comes from an archived run in a `results/` folder with its raw logs and the exact command that produced it. A figure with no archived run does not exist and will not appear in any video, post, or document.
- Verdict and classification tasks are scored with deterministic checks. An LLM judge scores free-text answers only, from a different model family than the generator to avoid self-preference, with its agreement against 20 hand-labeled cases published beside any judge score.
- The target customer is hypothetical and labeled as such wherever it appears.
- Known limits of the platform (Databricks Free Edition: serverless only, no GPU serving, quota-capped) are stated wherever they shaped a result.

## Models and revision pins

Every model behind the system, with its exact revision, or an honest TBD. A TBD row means treat any number produced with it as provisional.

| Role | Model | Where it runs | Revision pin |
|------|-------|---------------|--------------|
| Generator | `nvidia/Qwen3.8-Flash-Next-FP4-Local` | DGX Spark (128GB), vLLM, NVIDIA recipe: MTP spec decode 4 tokens, fp8 kv cache, b12x MoE backend; concurrency 8 during eval runs | `3c1a551a78413644741ed0057952b51e4d9df940` (verified 2026-12-20, pinned by commit; endpoint bearer-token auth) |
| Judge (free text only) | Gemma 4 12B QAT (primary candidate); Gemma 3 12B-class instruct (comparison candidate) | M5 Pro MacBook (48GB) | TBD (pinned after 20-case calibration) |
| Embeddings | nomic-embed-text-v1.5 (leading candidate) | MacBook | TBD |
| Reranker | TBD small cross-encoder | MacBook | TBD |
| Cloud baseline | TBD one small/fast-tier model | one cloud API, baselines and ~20% judge cross-check only | TBD (id + pricing verified at build) |
| Platform | Databricks Free Edition (non-commercial, no GPU serving, quota-limited) | serverless | n/a |

Embedding and reranking are separate small models from the generator: they turn text into search vectors and rescore top retrieval candidates. Their first production use is W2.

## Status

Week 1 in progress. Eval harness, benchmark, and baseline runs land in [01-infra-evals](./01-infra-evals/) as they are archived; serving configs are documented in [serving/spark-vllm.md](./01-infra-evals/serving/spark-vllm.md).
