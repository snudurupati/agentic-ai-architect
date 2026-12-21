# W6: The Pre-Sales Capstone

Week 6 assumes the hypothetical customer paid for this. So it ships the way anything customer-facing ships: discovery, review deck, eval report, and a demo someone can click.

## What lives here

- `DISCOVERY.md`: current state, five pain statements, constraints (data residency, no PII to third-party clouds, hypothetical budget), success criteria tied to the W1 and W2 tables.
- `ARCH_REVIEW.pdf`: the 10-12 slide architecture review. Every number on every slide cites its `results/` path.
- `AGENT_EVAL_REPORT.md`: the customer-readable agent report, task-class results vs the W1 thresholds, trajectory-check pass rates, the judge calibration note, limitations.
- `DEMO_SCRIPT.md` + `QA_LOG.md`: the 8-10 minute demo flow (discovery question, local-first run, governance gate fires, cost readout) and a colleague firing objections at it.
- `ui/`: a deliberately thin, read-only TypeScript demo surface: query box, agent steps, trace link, cost readout. Demo-grade by design.
- `results/`: the runs the deck cites.
