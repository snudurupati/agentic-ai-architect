# AGENTS.md

Working notes for AI coding agents in this repo. Single source of truth for agent instructions; per-tool instruction files (CLAUDE.md and friends) are retired deliberately.

## What this repo is

Two seasons, one measured build.

- **Season 1 (published, frozen):** the 8-week "Data Engineer to AI Architect" learning series. Folders `00_agentic_data_engineer` through `08_graph_substrate_capstone`, plus `cirriculum/`. History, not a working area. The Season 1 README's "Data Contract Validator" wording is frozen history; Season 2 does not continue that agent (the code never existed; the author ruled 2026-12-21 that Season 2 is its own thing).
- **Season 2 (active, re-based Dec 22 2026 - Jan 24 2027):** a 6-week public build of the **Metric Trust Auditor** into an enterprise-ready system, documented as a product. Given certified metric definitions and the SQL dashboards actually run, it returns a deterministic verdict per case (OK / DRIFTED / CONFLICTING / MISSING_CONTEXT / INJECTION_FLAG / PII_LEAK), the exact mismatch in cents, cited sources, an explanation, and a drafted repair. Deterministic code owns every number; the model owns only SQL semantic equivalence, explanation, and repair drafts. Public story: BI number trust against dashboards the customer already owns; the words "ontology" and "semantic layer" never appear in public artifacts. The private motivation (Applied AI Architect job search, 92-JD research) is spent market input, never referenced publicly. Weekly output: 1 video (15-25 min) + 1 LinkedIn post (250-350 words) + 1 interview story.
- The author is a senior data engineer (18+ yrs) with Databricks pre-sales background, building in public. Claim no software-engineering depth that the repo and videos do not show.

## Public-facing doctrine (mandatory, all public artifacts: READMEs, banners, infographics, brochure, video overlays, posts)

- Every public artifact reads as documentation for a real product a practitioner would use, written the way product docs are written at work: the customer's problem, what ships, evidence, commands. Never as a portfolio pitch.
- Banned in public: self-branding taglines (including "data architect who ships and measures agents"), "portfolio" framing, build-journey cadence ("six weeks making it survive", "every week ships"), any interviewer/hiring-manager/candidate reference, and the JD-research motivation. First-person voice is allowed for engineering narrative ("we measured", "run 3 drifted"), never for self-promotion.
- The spine phrase may appear only as the internal working title of the series (private docs, video file names), not as public marketing copy.
- Public also includes git history: commit messages and PR titles are written as if a customer is reading them (they are). Never announce a reframe from an older public framing; state only what the change delivers.

## Where things live

Start from these paths. Do not search the disk for them.

- Repo root: `/Users/snudurupati/Projects/agentic-ai-architect`.
- Vault folder (private): `/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/`.
- Static plan (authoritative): [APPLIED-AI-ARCHITECT-6WEEK-PLAN-V3.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/APPLIED-AI-ARCHITECT-6WEEK-PLAN-V3.md). v3, approved 2026-12-21 (Metric Trust Auditor). Read only the section `Week N` for the active week. The retired v2 (Data Contract Validator) lives in the vault `archive/`; never execute from it.
- Plan index: [Plan.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/Plan.md). Points at the plan; adds nothing.
- Living record: [Status.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/Status.md). Newest entry on top. Status.md wins on any conflict with the plan or this file.
- Evidence for every claim: Stage 1 research brief (92 JDs) [APPLIED-AI-ARCHITECT-BRIEF.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/APPLIED-AI-ARCHITECT-BRIEF.md), JD CSV `applied-ai-architect-jds.csv`, season diff [SEASON2-ANALYSIS-DIFF.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/SEASON2-ANALYSIS-DIFF.md). V2 use-case research (candidate scoring, golden-set families, fact tables): repo `archive/research/SEASON2-V2-RESEARCH.md`.
- Retired drafts: repo `archive/` (superseded V1 season2 folders and brochure), vault `archive/` (retired plan v2). Archive folders are read-only history.
- Per-week work lands in `season2/0N-<slug>/`: `01-infra-evals`, `02-retrieval-evals`, `03-reliability-mcp`, `04-governance`, `05-economics`, `06-presales`. Each with `README.md` (setup + how to run) and `results/` (archived runs: JSON, raw logs, exact commands).
- Video scripts, blog and LinkedIn drafts: `Season2/WeekN/` folders in the vault folder (create at week close).

## Environment (verify at first use; do not assume)

- **Generator:** `nvidia/Qwen3.8-Flash-Next-FP4-Local` on the DGX Spark (128GB), served with vLLM, concurrency 8 during eval runs. Actual launch args (MTP spec decode, fp8 kv cache, b12x backends; there is no `--language-model-only` in the real launch despite older notes): `season2/01-infra-evals/serving/spark-vllm.md` is the authority. The harness must disable model thinking via `chat_template_kwargs {"enable_thinking": false}` or parse the `reasoning` field. HF revision hash is pinned in `season2/README.md`; the plan's verify-at-build list governs.
- **Spark access:** ssh alias `Virinchi` (NVIDIA Sync ssh_config, hostname `virinci.local`). The vLLM container is managed by `~/run-vllm.sh` on the Spark; the endpoint API key lives in `~/.vllm_api_key` there, and the Mac-side harness key file is `~/.config/agentic-ai/spark_key` (never committed, never printed).
- **Judge:** a small NON-Qwen-family instruct model, local on the M5 Pro MacBook (48GB). Family difference from the generator is a hard rule (self-preference bias). Calibrated against 20 hand-labeled cases; agreement archived.
- **Embeddings + reranker:** small local models on the Mac, revisions pinned.
- **Cloud baseline:** exactly one cloud model (small/fast tier) used only for baselines and a ~20% judge cross-check sample. No other cloud dependencies.
- **Databricks:** author's account (veteran-ex-employee signup, pre-Free-Edition lineage), Free Edition terms apply. Author ruling 2026-12-21: Databricks-first; upgrading to a paid workspace is pre-approved when a needed capability is paywalled, and the paywall itself gets documented as an artifact. Verified Free limits: serverless-only (1 SQL warehouse, 2X-Small), no GPU serving, quota breach shuts compute for the day, Apps stop after 24h, no SSO/SCIM, non-commercial only. Genie Agents / metric views / MCP tiering on Free: the docs are silent, probe empirically in the author's own workspace before claiming anything.
- Scoring policy: deterministic checks for verdict/classification tasks; LLM judge only for free text.
- CI (GitHub Actions): unit tests + replay of archived runs + deterministic guardrail and regression checks. **No self-hosted runner on this public repo.** Nightly evals run locally on the Mac (launchd or cron) and commit their results.

## Layout and conventions

- **Season 1 folders (`00_..08_`, `cirriculum/`) are frozen.** Never edit them. Never move, re-point, or delete the existing `week-*` tags (Season 1 history).
- Season 2 releases are tagged `s2-w1` .. `s2-w6` per the plan's week closes. Tags are append-only: never move, re-point, or delete a tag.
- `season2/*/results/` is the only source of publishable numbers. No number appears in a video, post, README, or story without its archived run and command behind it.
- The hypothetical customer (US regulated financial services, sovereign angle) is defined in W1 and must carry a "hypothetical" label in every artifact.

## Honesty rules (mandatory, override everything else)

1. No self-reported results. Numbers come from `season2/*/results/`; anything not archived does not exist.
2. All hooks, outlines and stories use `[fill from run]` placeholders until the runs exist. Write final scripts and posts after runs, never before.
3. Label facts vs inferences vs hypotheticals in every artifact.
4. Every video and post has a limitations segment: what breaks, what was not tested, what Free Edition blocked.
5. Items marked "verify at build" in the plan are tasks to verify first, not assumptions to assert.

## Writing style (mandatory, all output)

- The author's voice profile is the authority for anything public-facing (blogs, video scripts, LinkedIn, READMEs, banners, docs): `/Users/snudurupati/Vaults/Buddhi/Projects/Voice-Profile.md`. Read its ground-truth sample before drafting public prose; its anti-pattern list applies to every draft.
- Lead with the answer. Short bullets. Be brief: the fewest sentences that stay correct.
- No em dashes in public-facing artifacts (READMEs, notebooks, video scripts, LinkedIn posts). Use a period, a colon, or a comma.
- Plain technical words. No AI filler ("delve", "leverage" as a verb, "robust", "seamless", "game-changer"), no throat-clearing openers ("In today's post...", "Let's dive in"), no signposted closers ("In conclusion").
- Spoken lines are the author's own voice; drafts must parse on first hearing. Do not polish drafts into AI flavor; the author rejects that.
- One question at a time to the author. Push back honestly when they are wasting time.

## Starting a week: the phrase "start s2wN"

That phrase (also accepted: "start week-NN") means one thing: coach the author through Season 2 week N. It never means: build the week. Run the boot sequence below on your own; no further setup instructions are needed.

Boot sequence, in this order, before any other action:

1. Read [Status.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/Status.md), newest entry first.
2. Read the `Week N` section of the plan (link above). Status.md wins where the two disagree.
3. Read the previous week's `season2/0(N-1)-*/README.md`: what actually shipped and what it found.
4. List `season2/*/results/`. Read the archived JSON before claiming anything about a measurement.
5. Read `git log --oneline -15` and `git tag`. Confirm the expected `s2-w(N-1)` tag from the last closed week exists. There is no tag before `s2-w1`; W1 restarts fresh under plan v3.
6. Check `git status --short`. Report any change to a tagged week's files. Do not revert it on your own.

Then reply with the Week Overview only. The overview is the whole reply. Nothing else.

### The week overview (the "start week-NN" reply)

The test: a reader who has not opened this repo in three weeks understands the week and can name the first step. Give three blocks, in this order, and nothing else:

1. **Overview: what this week is.** Two or three plain sentences. Name what the author builds and what a viewer or hiring manager does with the result. Use no term that needs prior repo context; define each term where it first appears.
2. **Overarching goal.** Name the deliverable and the one number the author must produce (metric + how it is measured; value is `[fill from run]` until archived). Name the later week that consumes this week's output and what that week cannot do without it.
3. **The steps at a glance.** The count, then one numbered line per step, six or fewer. Each line names the step and its one-line purpose. No commands, no code, no file contents here.

End with one line: say "go" to get Step 1 in full.

### The step-by-step detail (on the author's "go")

Coach one step at a time; never send all steps at once. Each turn gives exactly one step: the file or folder it happens in, what the author types or runs (the full line, never `...`), the output they should see, and how they tell the output is right. State the pass test at the step where a number is read: the numbers to compare, the archived file each comes from, and the threshold from the W1 success-criteria table.

A goal created for a week must be a coaching goal. The agent teaches, reviews, unsticks, and writes scaffolding on request (configs, CI yml, README skeletons, notebook stubs). **The author writes the deliverable code and runs the measurements.** Never write the week's eval harness, agent code, or results on the author's behalf unless explicitly asked for that file.

Failure signals: the author asks what the week is, says they are confused, or cannot name the first step. On any of these, rewrite the overview from scratch; do not defend it.

## Status.md update duty (after EVERY session, no exceptions)

At the end of every working session in this repo, the agent appends a dated entry to [Status.md](/Users/snudurupati/Vaults/Buddhi/Projects/Applied AI/Status.md), newest on top. The entry records:

- What was done (files, commands run, tags created).
- Measurements produced or re-run, each with its `season2/*/results/` path; or "none".
- Decisions taken or plan deviations, with reason. Status.md is now ahead of the plan where they differ.
- Verify-at-build items resolved or still open.
- Next actions for the next session.

Rules: append-only, newest on top. Never rewrite or delete older entries. Never edit the plan file; propose scope changes in Status.md and wait for the author's approval. Never edit vault files other than Status.md unless explicitly asked. Never write secrets or `.env` content into Status.md or any repo file.
