# Spark serving: vLLM + Qwen3.8 FP4

Reproducible definition of the generator endpoint every eval run hits. Facts verified 2026-12-20 on the DGX Spark (128GB, GB10), unless marked otherwise.

## What runs

- Image: `eugr/spark-vllm-b12x:nightly-20261015`, container `vllm-spark-128gb-qwen38-flash-next`, restart policy `unless-stopped`.
- Model: `nvidia/Qwen3.8-Flash-Next-FP4-Local`, **pinned to revision `3c1a551a78413644741ed0057952b51e4d9df940`** via `--revision`. Verified in engine logs (`revision=3c1a...`, not `main`). The HF repo has no release tags, only moving branches (`main`, `gb10`, `gb202`), so a commit hash is the only identifier that cannot be re-pointed upstream.
- Launch: `~/run-vllm.sh` on the Spark. The script reads the endpoint key from `~/.vllm_api_key` at run time, the key never lives in the script or in git.

## Key vLLM args (full list in the script)

| Arg | Value | Why it matters for measurements |
|---|---|---|
| `--revision` | `3c1a551a...` | Reproducibility, see above |
| `--max-num-seqs` | 8 | Server-side cap matches eval concurrency 8 |
| `--max-model-len` | 262144 | Context budget |
| `--speculative-config` | `{"method":"mtp","num_speculative_tokens":4}` | MTP spec decode inflates tokens/sec vs vanilla decoding, must be stated with any throughput number |
| `--kv-cache-dtype` | fp8 | Memory/quality tradeoff of the NVIDIA recipe |
| `--quantization` | modelopt_mixed | FP4-family quantization, quality delta is measured in W1, not assumed |
| `--load-format`, `--linear-backend`, `--moe-backend`, `--gdn-decode-kernel` | b12x | Blackwell-optimized backends of this image |
| `--reasoning-parser` | qwen3 | Model emits reasoning by default (observed 26 reasoning tokens on a trivial prompt); eval harness disables thinking or parses `reasoning` for verdict cases |
| `--gpu-memory-utilization` | 0.8 | Leaves headroom on the unified 128GB |

## Deviation note (honesty rule 5)

The plan and AGENTS.md state the NVIDIA recipe flag `--language-model-only`. The actual launch does **not** contain it; this image/config is the verified reality as of 2026-12-20. If upstream docs require it, that is a config change to make deliberately, then re-verify and re-pin, not folklore to assert.

## Reproduce

1. On the Spark: `./run-vllm.sh` (the script force-removes and recreates the container; `docker start` alone does NOT pick up script or key changes).
2. Verify: `docker logs vllm-spark-128gb-qwen38-flash-next 2>&1 | grep -m1 -oE 'revision=[^,]*'` prints the pinned hash.
3. Auth smoke from the LAN: `curl http://<spark>:8000/v1/models -H "Authorization: Bearer $(cat ~/.vllm_api_key)"` lists the model.
4. Concurrency-8 smoke: 8 parallel chat completions, expect 8x `200`, no timeouts.

## Access control

Bearer-token auth (`--api-key`) on a LAN-fixed IP. Token values live only in `~/.vllm_api_key` (Spark) and `~/.config/agentic-ai/spark_key` (Mac harness). Never committed, never logged.

## Not yet

- OTel traces: `otlp_traces_endpoint=None` in engine config. Instrumentation lands later this week (plan's Sat task), every demo video shows that trace view.
- `gb10` branch deployment configs (NVIDIA's GB10-tuned path, `98bda8ed...`): benchmarked as a serving-config comparison in W5, pinned here as a known candidate, not adopted.
