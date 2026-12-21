# The Agentic AI Architect

## Season 2 (Dec 15, 2026 - Jan 24, 2027): Metric Trust Auditor, engineered to enterprise requirements

![Season 2 brochure](./season2/SEASON2-BROCHURE.png)

Enterprises have an AI adoption mandate, but they are struggling with it. The VP of Analytics has an AI budget that grows every quarter, but the team is struggling to move past the POC and productionize AI use cases. The CDW team is being asked to onboard AI agents on a platform built to feed and run BI reports, which took 15 years and a serious budget to stand up.

The anxiety to succeed is on both sides of the aisle. While one is spending millions on AI promises without seeing any ROI, the other is watching competitors make a move. The barrier to entry seems so enormous that some teams are just standing on the sidelines, waiting for something to give.

The barrier is formidable, and it’s an evidence problem. Before an agent can touch customer data, someone has to be able to say how often it is right, what it does when a tool dies mid-request, who audited what it read, and what each request costs. POCs skimp on the evidence so the demos stay demos.

I believe agentic AI is the next architecture for enterprise data, the way warehouses were the last one, and I believe an enterprise should be able to use agentic AI and see ROI from it too. This repo attempts to lower that barrier to entry, and the vehicle is the Metric Trust Auditor. Three dashboards say three different revenues, the certified definition sits unread in a YAML, and the number leadership quotes drifts from the query that produced it. The auditor returns a verdict per metric with the mismatch in exact cents, cited sources, and a drafted repair, every number computed by code and every claim backed by an archived run. 

* Measured quality on a fixed 25-case benchmark with a calibrated LLM judge and OpenTelemetry traces. Retrieval tested head-to-head on identical queries. 
* Crash recovery and approval gates. Least-privilege access with audit trails. 
* Three compute tiers measured and routed per task. 
* Based on a hypothetical US-regulated financial-services firm.

Season 2 includes: 

* a complete working blueprint of an enterprise-grade AI agent, 
* the eval harness, 
* the judge, 
* the audit trail, 
* the cost model and 
* every config behind them, 

All running on local hardware so your team can make the first move into agentic AI without breaking the bank.

Start at [season2/README.md](./season2/README.md). The Season 1 curriculum below is the engineering history of this agent.

---

## Season 1 (frozen): The Agentic AI Architect, 8-Week Curriculum

**From Data Engineer to AI Systems Architect.**

This curriculum was written for a different reader in the same fear: the data engineer with fifteen or twenty years of the craft in their hands, watching agentic AI flood every meeting room, wondering whether the decades they earned are about to be disqualified. The attempt was to sit beside them and say the barrier is smaller than it looks, here is one experiment a week, cross it with me. Each folder corresponds to a week of study, moving from LLM fundamentals to building a production-ready **Data Contract Validator** agent, the same agent Season 2 now engineers for the enterprise.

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
