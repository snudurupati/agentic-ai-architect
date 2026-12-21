# Research brief: design the evidence for Season 2 plan version 2

You are a topic-research agent. Follow the topic-research skill exactly: confirm or kill every hypothesis with dated, linked evidence; classify every finding durable versus transient; run a deliberate counter-evidence pass; end with a cut list and a "what wasn't checked" section. Then produce the proposed plan described in the Output spec. Do not pad; every line must be citable or clearly labeled inference.

## Context you must accept as settled (do not re-open)

A senior data engineer (18+ years, ex-Databricks pre-sales, 5-year tenure) is running a 6-week public build series in this GitHub repo: /Users/snudurupati/Projects/agentic-ai-architect. The series publishes weekly: one 15-25 minute video, one LinkedIn post, one archived eval run per claim. The season's core claim is that most enterprise AI fails to reach production for lack of evidence (how often the agent is right, what it does when tools fail, who audited it, what it costs), and the series answers that by measuring everything and archiving every run with its command under season2/*/results/.

Version 1 of the plan chose a "Data Contract Validator" agent that checked incoming data rows against schema rules. The author rejected that use case on 2026-12-21 for two reasons, both binding:

1. Schema and quality checks are solved deterministically and for free by existing tools (Databricks Delta Live Tables expectations, Great Expectations, dbt tests). An LLM agent doing that work is a probabilistic re-implementation of a deterministic problem; a knowledgeable viewer would dismiss the series in the first video.
2. The persona is wrong. Job failures and PII-in-gold-table are platform/CDW team problems with platform team ownership. The author ruled that the season targets the Analytics and business side of the aisle instead: the analytics engineers, BI owners, business analysts, and the VP of Analytics who holds the growing AI budget.

The author's new direction, which your research must ground in evidence rather than take on faith: Databricks, a company above an 8 billion dollar revenue run rate growing roughly 70 percent year over year, announced it will invest new capital in two areas, quoted from the press release: "Genie, its always-on, autonomous agent for enterprise work, and Unity Ontology, its open, governed context layer that connects a company's business knowledge to every use of AI." Databricks additionally announced it is open-sourcing the ontology component under the name Unity Ontology. The author's read: where Databricks spends capital and open-source effort is where enterprise budgets and applied-AI-architect demand are heading, and the analytics side's real burning pain is that AI tools give confident wrong answers because the business meaning of the data (metrics, entities, relationships, definitions) lives in senior people's heads rather than in any governed, machine-readable layer.

The season's fixed inventory and constraints, binding on the plan:

- Generator model: nvidia/Qwen3.8-Flash-Next-FP4-Local served by vLLM on an NVIDIA DGX Spark (128GB unified memory), LAN endpoint, pinned revision 3c1a551a78413644741ed0057952b51e4d9df940, concurrency 8.
- Judge and small models (embeddings, reranker): local on an M5 Pro MacBook with 48GB. Judge must be a non-Qwen family model.
- Databricks Free Edition workspace only: serverless only, no GPU serving, quota-capped (quota breach stops compute for the day), non-commercial use only, no SSO/SCIM.
- Exactly one cloud API model allowed, small/fast tier, for baselines and a 20 percent judge cross-check sample. No other cloud dependencies.
- No self-hosted CI runner on the public repo; nightly evals run locally on the Mac via launchd and commit results.
- Calendar reality: the season window ends January 24, 2027. It is currently day 7 of 40. Week 1's evidence machine is largely standing: pinned serving config, verified endpoint, documented reproducibility rules. The agent itself, its golden set, harness scoring details, baselines, and the first video are all still pending and all depend on the use case you research.

## Spine: five sub-topics, hypotheses to confirm or kill

**A. The Databricks capital-allocation claim (verify the primary record).**
- H1: The 8B run rate, the 70 percent growth figure, and the two investment areas (Genie and Unity Ontology) appear as stated in official Databricks announcements. Verify the exact quotes, dates, and URLs. Candidate sources named by the author, verify rather than trust: https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year and https://www.databricks.com/company/newsroom/press-releases/databricks-introduces-unity-ontology-open-governed-context-every
- H2: The open-sourcing claim is precise: find what exactly was open-sourced (repository, license, first release date, what the code actually contains), under what name, and whether the open-source component is usable without a paid Databricks contract. Kill criterion: if "open-sourced" is marketing language for a spec or a managed feature with no runnable open code, say so plainly and quantify what remains closed.
- H3: Genie and Unity Ontology availability today: which capabilities are generally available, which are preview or beta, and which (if any) are reachable on a Free Edition workspace or via the open-source component on local hardware. This single finding constrains the entire plan, so report it as a hard fact table (capability, tier, Free Edition yes/no, local yes/no, source, date verified), verified against current documentation, not memory.

**B. The analytics-side pain (independent evidence, not vendor narrative).**
- H4: Analytics and business-side teams have a documented, current, severe pain in trusting self-service answers and AI answers from enterprise data, distinct from platform pain. Require at least three evidence classes: practitioner post-mortems or engineering blogs, conference or community material (e.g., dbt/Analytics engineering community discussions on semantic-layer pain), and analyst or industry writing. Date each.
- H5: Metric-definition drift and missing governed context are named causes of failed or distrusted AI/BI deployments in those sources (examples like three dashboards reporting revenue three ways, chat agents hallucinating business semantics). Find real documented instances, not hypotheticals.

**C. The demand signal for this exact work (check the repo's own research and refresh it).**
- H6: The author's earlier 92-job-posting research (read /Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/APPLIED-AI-ARCHITECT-BRIEF.md and the CSV it cites) supports analytics-side governed-context work specifically: confirm or refute that clusters like customer-facing (92 percent), governance (79 percent), and evals (68 percent) map onto semantic-layer, metrics-layer, or Genie-like agent work. Then spot-check 2026-late postings for Databricks Applied AI Architect and comparable roles for mentions of Unity Catalog, Genie, semantic layer, metrics store, or ontology. If the JD language does not mention these, report that honestly as counter-evidence to the thesis.

**D. The candidate agent (what the season actually builds, must be evaluable and not already solved).**
- H7: A concrete agent use case exists that satisfies all five tests: (1) it serves the analytics-side persona, (2) it does work that deterministic tools cannot do (judgment, drafting, drift detection, explanation), (3) it can be scored with deterministic checks on verdicts plus an LLM judge on free text, (4) a 25-case golden set with hand-labeled expected verdicts is constructible in days by one expert author, (5) it is buildable in roughly five remaining weeks on the fixed inventory above. Evaluate at least these candidates and propose better ones if evidence supports it: (a) a context-authoring agent that drafts and maintains governed business definitions (entities, metrics, relationships, synonyms) from table metadata, query logs, and documentation, for review by a human; (b) a context-audit agent that detects drift or contradiction between certified metric definitions and observed data reality (a metric definition that no longer matches the tables it queries); (c) a refusal-and-citation gate for a Genie-like question-answering flow that refuses or flags answers when governed context is missing, instead of guessing. For each candidate, report what exists today as products or open source (Databricks AI/BI Genie, Unity Catalog metrics/features, dbt Semantic Layer, Cube, Looker LookML, OpenStack/other ontology projects, any Genie-cookbook-style open code) and what gap remains for an agent to fill.
- H8: The golden-set families for the chosen agent are derivable (for example: clean case, drifted-definition case, missing-context refusal case, prompt-injection-in-metadata adversarial case, PII-in-definition-leak case), and verdicts for them are checkable without arguing semantics.

**E. Counter-evidence (mandatory, its own pass).**
- Hunt the strongest available arguments against the whole arc: the semantic-layer graveyard (prior metric-layer efforts that failed to get adoption and why, LookML/dbt metrics/Cube adoption reality), evidence that Genie works adequately without a custom governed ontology, evidence that ontology projects are vendor lock-in theater, and any credible practitioner claim that a solo agent on this layer is a thin wrapper over CRUD. Include at least one sub-topic where the honest answer is "already handled well by existing tools." Also check the risk that Unity Ontology is too new (post-open-source, thin docs, moving APIs) to build against in five weeks, and say what the fallback is if the team cannot touch it today.

## Classification axis

durable = follows from what enterprise data and LLMs fundamentally are (business meaning is tacit, models are ungrounded without context, trust requires audit), would survive the next model release or Databricks version. transient = a 2026 product gap or hype wave plausibly closed by the next release, which would make the season dated. Classify every finding, one-line reason each. The plan must build on durable findings and treat transient ones as demo-of-the-moment at most.

## Bar for usable findings

- Every claim: source, URL, date; software claims verified against current docs with the version or release name checked; no memory-only claims.
- Free Edition and open-source availability findings must cite the specific current doc or license file, not a blog summary.
- A finding that cannot be exercised on the fixed inventory (Spark, MacBook, Free Edition, one cloud model) cannot be a week's build task; it may be documented as a constraint or a comparison baseline.
- Vendor marketing (Databricks blog, press release) counts for strategy signals (where capital flows), never as evidence that users have the pain.

## Source priority

1. Primary: the two press releases above, Databricks documentation for Genie / Unity Catalog / Unity Ontology, the open-source repository and its LICENSE, release notes.
2. The repo's own vault research files (APPLIED-AI-ARCHITECT-BRIEF.md, SEASON2-ANALYSIS-DIFF.md, APPLIED-AI-ARCHITECT-6WEEK-PLAN.md) to inherit and challenge prior findings.
3. Independent practitioner evidence: engineering blogs, conference talks, credible industry analysis.
4. Community and social sources (Reddit, X, forums) last, rate-limited; if blocked, note them under what wasn't checked.

## Output spec

Write one file: /Users/snudurupati/Projects/agentic-ai-architect/.research/SEASON2-V2-RESEARCH.md, structured as:

1. Summary (the headline findings, and the single recommendation).
2. Per sub-topic A through E: findings with durable/transient rating, evidence with links and dates, and the concrete implication for the plan.
3. Fact table: Genie and Unity Ontology capabilities versus Free Edition versus local open-source availability.
4. Recommended agent: the one use case, its inputs and outputs, its deterministic-checkable verdict fields, its five golden-set families with 2 example cases each fully written, and the exact weekly build sequence for the remaining five weeks (calendar dates December 22 through January 24, video and LinkedIn post per week, honoring the honesty rules: every published number from an archived run, hypothetical customer labeled, limitations segment every video).
5. Rejected candidates with reasons (the cut list).
6. Counter-evidence section.
7. What wasn't checked.

Label everything you propose as a proposal pending the author's approval; the existing plan file is frozen and you must not modify it or any file outside the .research folder.
