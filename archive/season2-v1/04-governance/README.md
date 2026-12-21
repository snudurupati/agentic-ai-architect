# W4: Governance and a Governed MCP Surface

My hypothetical customer is a US regulated financial-services firm (hypothetical, stated on purpose). Their first question is not what the agent does, it is how you know it never leaks PII or oversteps its tools. This folder is the answer, as logs.

## What lives here

- Unity Catalog SQL: catalogs, schemas, grants to a service token, with a who-reads-what audit walkthrough.
- `gateway/`: a local gateway in front of the model endpoints: per-client keys, allowlisted models, structured audit log, rate limit.
- MCP server scope configs: the agent gets one tool-scope bundle, a read-only client gets a narrower one, and a read-only client calling a write tool gets denied and logged. The denial log is the demo.
- Guardrails as CI gates: injection and PII input filters, output validators, wired so any PR touching prompts must pass the W1 golden set including the PII cases.
- `THREAT_MODEL.md`: one page, STRIDE-lite, plus what the Free Edition (no SSO/SCIM, no account console) stops me from doing properly.
- `results/`: blocked-attempt and denied-scope logs, and the red-team set (its zero-leak claim is `[fill from run]`).
