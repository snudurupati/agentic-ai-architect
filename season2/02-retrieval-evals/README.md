# W2: Retrieval Quality, Measured

The validator answers questions about contracts, and a wrong field definition is a wrong verdict with confidence. So before touching the generator, I measure the retrieval underneath it, on the same 25 labeled queries every time.

## What lives here

- `retrieval_golden.jsonl`: 25 queries with labeled relevant chunks, plus the frozen (hashed) corpus snapshot from the Season 1 fixtures.
- `ablations/`: three configs, naive vector, hybrid (BM25 + vector), hybrid + rerank. The embedding model and reranker are small local models on the Mac, separate from the generator on the Spark.
- Delta table + AI Search Delta Sync setup scripts, so the managed Databricks index and the local hybrid index answer the identical query set.
- `EVAL_REPORT.md`: the customer-readable report, recall@5/10, nDCG@10, p95 retrieval latency per config, two failure examples with root causes, a recommendation.
- `results/`: archived runs with commands. The rerank quality gain and its latency cost are both `[fill from run]`.
