# W5: Three-Tier Economics and the Router

Local AI is not free. It is cheaper in a different currency: GPUs and patience instead of invoices. This week measures the exchange rate, then makes the agent route around it.

## What lives here

- `bench/`: same task set per tier. Spark at concurrency 1/4/8 (tokens/sec, TTFT p50/p95, utilization), the Mac small models in the request path (embeddings, reranker, judge), and the single cloud baseline at list price. Raw logs archived.
- `router/`: a supervisor agent that classifies each request and hands it to a sub-agent via typed (Pydantic) handoffs: hard reasoning to the Spark generator, extraction and rerank and judging to the Mac small models, overflow to the cloud baseline. Trajectory checks assert the router picked the right tier, not just the right answer.
- TCO notebook + PDF for the hypothetical customer: pilot, department, regulated enterprise, with every assumption in a labeled table.
- `results/`: archived runs. The local-vs-cloud cost per 1k requests and the quality delta are both `[fill from run]`.
