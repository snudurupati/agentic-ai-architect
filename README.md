# The Agentic AI Architect

## Season 2 (Dec 15, 2026 - Jan 24, 2027): The agent that worked on my laptop, six weeks making it survive an enterprise

![Season 2 brochure](./season2/SEASON2-BROCHURE.png)

Season 1, the frozen curriculum below, answered "can a data engineer learn to build an agent". Season 2 answers the questions an interviewer actually asks, and most candidates can't: how wrong does your agent get, what does it do at a customer's site when a tool times out, who audited it, and what does each request cost.

I take the Data Contract Validator agent from Season 1 and, one week at a time, give it an enterprise property. A 25-case golden dataset (a fixed set of test cases with expected answers) plus an eval harness with deterministic scoring, a calibrated LLM judge and OpenTelemetry tracing, and baseline numbers for the local model against a single cloud API (W1). Retrieval tested on identical queries (W2). Crash recovery and approval gates (W3). Least privilege with audit trails (W4). Three compute tiers measured and routed per task (W5). A customer-ready demo with a review deck to close (W6).

Everything hangs on two rules, and you will hear both in every video. Every number in a video, post, or README comes from an archived run in `season2/*/results/`, commands included, so a number with no archived run does not exist. And the customer I build toward, a US regulated financial-services firm that cannot send data to third-party clouds, is hypothetical, labeled as one everywhere.

I am a data architect who ships and measures agents. Start at [season2/README.md](./season2/README.md).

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
