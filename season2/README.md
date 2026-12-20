# Season 2: The agent that worked on my laptop

Six weeks making it survive an enterprise. The agent is the Season 1 Data Contract Validator, and each week adds one enterprise property to it. Every week closes with a video, a post, and a folder of archived runs, because a claim without a run behind it is just an opinion.

![Season 2 brochure](./SEASON2-BROCHURE.png)

## The weeks

| Week | Folder | What it adds |
|------|--------|--------------|
| W1 | [01-infra-evals](./01-infra-evals/) | Measured quality: golden set, eval harness, judge calibration, CI regression gate, baselines |
| W2 | [02-retrieval-evals](./02-retrieval-evals/) | Retrieval evidence: 3-config ablation plus Databricks Delta Sync vs local hybrid, customer-readable report |
| W3 | [03-reliability-mcp](./03-reliability-mcp/) | Reliability: crash resume, human-in-the-loop, failure injection, trajectory checks, one real incident story |
| W4 | [04-governance](./04-governance/) | Governance: Unity Catalog, gateway audit log, governed MCP scopes, guardrails as CI gates |
| W5 | [05-economics](./05-economics/) | Economics: tier benchmarks, supervisor/sub-agent router with typed handoffs, TCO sheet |
| W6 | [06-presales](./06-presales/) | Packaging: discovery doc, architecture-review deck, agent eval report, live demo |

## Models and revision pins

Every model used by this season, with its exact revision, or an honest TBD. If a row is still TBD, treat any number produced with it as provisional.

| Role | Model | Where it runs | Revision pin |
|------|-------|---------------|--------------|
| Generator | `nvidia/Qwen3.8-Flash-Next-FP4-Local` | DGX Spark (128GB), vLLM (docker, NVIDIA recipe: `--language-model-only`, MTP spec decode 4 tokens, fp8 kv cache, b12x MoE backend), concurrency 8 during eval runs | `3c1a551a78413644741ed0057952b51e4d9df940` (verified 2026-12-20, pinned by hash; endpoint bearer-token auth) |
| Judge (free text only) | Gemma 4 12B QAT (primary candidate); Gemma 3 12B-class instruct (comparison candidate) | M5 Pro MacBook (48GB) | TBD (pinned after 20-case calibration; the judge must not be from the generator's model family, that is the self-preference problem) |
| Embeddings | TBD small model | MacBook | TBD |
| Reranker | TBD small cross-encoder | MacBook | TBD |
| Cloud baseline | TBD one small/fast-tier model | one cloud API, baselines and ~20% judge cross-check only | TBD (id + pricing verified at build) |
| Platform | Databricks Free Edition (non-commercial, no GPU serving, quota-limited) | serverless | n/a |

Embeddings and the reranker are separate small models from the generator, they turn text into search vectors and rescore the top retrieval candidates. Their first real work is W2.

## Rules of the season

- Publishable numbers live in `*/results/` folders only, with the raw logs and the exact command that produced them. No archived run, no number.
- Deterministic checks score verdict and classification tasks. The LLM judge only scores free text, and its own agreement with 20 hand-labeled cases is published next to any judge number.
- The customer (US regulated financial services, data residency required) is hypothetical and labeled as one in every artifact.
- Every video ends with what breaks, what was not tested, and what the Free Edition quota blocked.

## Status

Week 1 in progress: eval harness, golden set, and baseline runs land in [01-infra-evals](./01-infra-evals/) as they are archived.
