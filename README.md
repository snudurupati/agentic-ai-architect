# The Agentic AI Architect

## Season 2 (Dec 15, 2026 - Jan 24, 2027): Data Contract Validator, engineered to enterprise requirements

![Season 2 brochure](./season2/SEASON2-BROCHURE.png)

Every enterprise I know is standing in the same room right now. The VP of Analytics has an AI budget that gets larger every quarter and a demonstration pile that never becomes a deployment. The CDW team is being asked to bring agents into the house while the house itself, the platform that took fifteen years and serious money to build, still runs on pipelines and BI reports, which is the right architecture for the world it was built for. The fear is on both sides of the room. One side is spending millions on AI promises without seeing a return and can no longer explain the spend. The other side watches competitors move and worries the head start is being spent down. And the barrier to walking through feels enormous, so most teams never walk through.

Nobody in that room is slow, and nobody is wrong to be careful. The barrier is real, and it is mostly an evidence problem: before an agent can touch customer data, someone has to be able to say how often it is right, what it does when a tool dies mid-request, who audited what it read, and what each request costs. Almost nobody measures, so almost nobody can answer, so the demos stay demos.

I believe agentic AI is the next architecture for enterprise data, the way warehouses were the last one, and I believe an enterprise should be able to see that building standing before it pays for the ground. This repo is that building, built once, properly, in public, so a team like yours can walk in through the front door. The vehicle is the Data Contract Validator: the first honest check of whether enterprise data is ready for agents at all. Then, one property at a time, the things an enterprise deployment requires of any agent. Measured quality on a fixed 25-case benchmark with a calibrated LLM judge and OpenTelemetry traces. Retrieval tested head-to-head on identical queries. Crash recovery and approval gates. Least-privilege access with audit trails. Three compute tiers measured and routed per task. The customer it is shaped for, a US regulated financial-services firm, is hypothetical and labeled as such; the engineering is not.

What you get from this season, in one line: a complete working blueprint of an enterprise-grade AI agent, the eval harness, the judge, the audit trail, the cost model and every config behind them, all running on hardware you can buy today, so your team can take the first step into agentic AI without breaking the bank.

Two rules keep this honest, and they hold everywhere in the repo. Every published number comes from an archived run in `season2/*/results/`, commands included, so a number with no archived run does not exist. And the customer scenario is hypothetical, labeled everywhere it appears.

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
