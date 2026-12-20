# W3: Agent Reliability, State, and the Incident Story

An agent that cannot survive a tool timeout is a demo. This week I break my agent on purpose and keep the traces, then publish the worst failure as an incident report.

## What lives here

- Agent + LangGraph checkpointer config: kill the process mid-run, resume to the same state.
- Human-in-the-loop node: risky or uncertain actions pause for a human decision and resume on it, both paths tested.
- `failure_tests/`: injected tool timeout, malformed tool JSON, empty retrieval result, model refusal, with graceful degradation asserted.
- `trajectory_checks/`: per-case assertions on tool choice and tool arguments, so "right answer, wrong path" fails CI.
- `INCIDENT_001.md`: one real failure mined from the week's traces, timeline by trace ID, root cause, fix, regression test added.
- `results/`: archived runs for the resume matrix, the failure suite, and the trajectory suite.
