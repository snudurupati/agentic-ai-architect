# The Agentic AI Architect

## Season 2 (Dec 15, 2026 - Jan 24, 2027): The agent that worked on my laptop, six weeks making it survive an enterprise

![Season 2 brochure](./season2/SEASON2-BROCHURE.png)

Enterprises run agent demos in an afternoon and still cannot ship one to a customer a year later. The gap is evidence, not capability: nobody can show how often the agent is right, what happens when a tool times out mid-request, who audited what it read, and what each request costs.

Season 2 closes that gap for one working agent, a data contract validator built in Season 1, against the constraints of a US regulated financial-services customer (hypothetical, labeled as such). Over six weeks it gains, in order: measured quality from a 25-case benchmark with a calibrated LLM judge and OpenTelemetry tracing; retrieval tested on identical queries; crash recovery and approval gates; least-privilege access with audit trails; three compute tiers measured and routed per task; and a customer-ready demo with a review deck.

Two rules hold the whole thing accountable, and they appear in every artifact. Every published number comes from an archived run in `season2/*/results/`, commands included, so a number with no archived run does not exist. And the customer scenario is hypothetical, labeled everywhere it appears.

Start at [season2/README.md](./season2/README.md). The Season 1 curriculum below is the frozen history the agent came from.

---

## Season 1 (frozen): The Agentic AI Architect, 8-Week Curriculum

**From Data Engineer to AI Systems Architect.**

This repository hosts the code and curriculum for the 8-week "Agentic AI Architect" roadmap. Each folder corresponds to a week of study, moving from LLM fundamentals to building a production-ready **Data Contract Validator** agent.

## 📂 Curriculum Structure

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Week&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Topic | Key Concepts |
|:-----------|-------|--------------|
| **[Week&nbsp;0](./00_agentic_data_engineer)** | **The Agentic Data Engineer** | *The original demo. How to start thinking like an agent.* |
| **[Week&nbsp;1](./01_stochastic_cpu)** | **The Stochastic CPU** | Latency, tokens, and the "new compute" mindset. |
| **[Week&nbsp;2](./02_structured_output)** | **Structured Output** | Making LLMs deterministic with Pydantic. |
| **[Week&nbsp;3](./03_rag_fundamentals)** | **RAG Fundamentals** | Vector databases, embeddings, and semantic search. |
| **[Week&nbsp;4](./04_advanced_rag)** | **Advanced RAG** | Hybrid search, re-ranking, and overcoming retrieval failures. |
| **[Week&nbsp;5](./05_agent_orchestration)** | **Agent Orchestration** | Moving from chains to state machines (LangGraph). |
| **[Week&nbsp;6](./06_multi_hop_reasoning_GraphRAG)** | **Multi-Hop Reasoning with GraphRAG** | Entity Resolution, Semantic Bridging and Explainable AI. |
| **[Week&nbsp;7](./07_continued_pre_training)** | **Continued Pre-Training** | Model Fine-Tuning using CPT |
| **[Week&nbsp;8](./08_graph_substrate_capstone)** | **The Bake-off** | CPT vs. GraphRAG Head-to-Head. |

## 🚀 Getting Started
1. Clone the repo:
   ```bash
   git clone [https://github.com/snudurupati/agentic-ai-architect.git](https://github.com/snudurupati/agentic-ai-architect.git)
