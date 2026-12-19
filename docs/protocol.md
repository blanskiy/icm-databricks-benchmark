# Study protocol

Written before any run. Changes after the first full run are listed at the bottom with a reason.

## Hypotheses

| # | Hypothesis | It is wrong if |
| --- | --- | --- |
| H1 | ICM quality is equal or higher | Execution accuracy is lower than the best baseline |
| H2 | ICM costs less per correct answer | Dollars per correct answer are higher |
| H3 | ICM is slower end to end | Latency is equal or lower |
| H4 | ICM scales worse with many users | Throughput and errors hold up as well as baseline |
| H5 | ICM is cheaper to change | Rule changes touch more files or cause more regressions |

H3 and H4 are written against ICM on purpose. The ICM paper says it is not built for
real-time multi-agent work or many concurrent users.

## Data and questions

- Data: `samples.tpch` (public, built into every workspace).
- Business rules: metric definitions and rules written in `icm/reference/`. The same text feeds every arm.
- Question set: 15 dev questions (for tuning) and 40 test questions (for results). Each has gold SQL.
- Grading: run the agent's SQL and the gold SQL. Compare result sets with `eval.grade.same_result`: rows in any order, rates within 0.00005, money and counts within 0.005, text case-insensitive after a trim.

## Arms

| Arm | Model | Context |
| --- | --- | --- |
| G1 Genie hand-built | Databricks-managed | Instructions typed in the UI, one block |
| G2 Genie ICM-built | Databricks-managed | Instructions, example SQL and metrics from `icm/reference/`, deployed by bundle |
| A Monolithic | Claude Sonnet 5.5 | All rules in one system prompt |
| B RAG | Claude Sonnet 5.5 | Rules chunked into Vector Search, top-k per question |
| C ICM staged | Claude Sonnet 5.5 | Plan, build, review stages; each loads only its named files |
| A and C on an open model | DeepSeek V4.1 Flash | Checks the "model-agnostic" claim |

Genie arms run on a model we do not choose. So for Genie, ICM can only change how rules are
organized and maintained. We expect small runtime gaps there and larger change-cost gaps.

## Fair-test rules

1. Same model, temperature (0), max tokens and tools in every code-agent arm.
2. Same business rules text in every arm. Only packaging differs.
3. Prompt caching on for every arm the model supports it for.
4. Two tuning rounds per arm on the dev set, then frozen.
5. Results only from the test set. 2 repeats per question.
6. Judge model from a different family than the agent model. Judges are blind to the arm.
7. A human checks a 10% random sample to calibrate the judges.
8. All results are published, good or bad.

## Measurement

- Traces: MLflow 3, one experiment per run, run tags `arm`, `model`, `question_id`, `repeat`.
- Tokens: from trace spans.
- Dollars: `system.serving.endpoint_usage` joined to `system.billing.usage` and list prices.
- Genie: Agent Mode API, called as a user. Warehouse cost from `system.billing.usage`.
- Load: 1, 5 and 10 concurrent users for 5 minutes per arm. Count errors and throughput.
- Change cost: 5 planned rule changes, applied to each arm. Count files touched and test regressions.

## Budget

Hard cap: $100 for the whole study. Budget alert at $50 and $80. Small pilot before full runs.

## Changes before the first full run

Made after the untuned dev baseline (14 Dec 2026), before any test-set run:

- Every question now names the columns to return. "Which segment..." had no column list, so a correct
  one-column answer failed against a two-column gold answer.
- Text values compare case-insensitively ("express" = "Express"). Numbers: rates within 0.00005,
  money and counts within 0.005.
- Sonnet 5.5 rejects a temperature setting, so Claude arms run at the model default.
- The RAG arm uses an in-memory index over a Databricks embedding endpoint, not a Vector Search
  endpoint (same retrieval, no fixed hourly cost).
- Databricks-hosted Claude is blocked for this account; Claude runs on an external-model endpoint
  with the author's Anthropic key. The open model is gpt-oss-120b (DeepSeek is not offered here).

## Changes after the first full run

Two tuning rounds on the dev split, logged with reasons in docs/tuning.md. No edits to
`icm/reference/*.md`, no question-specific hints, nothing copied from gold SQL.

## Final arm configurations (locked, tag `protocol-locked`)

Shared by every code-agent arm (`agents/common.py`): the same OpenAI-compatible client, the
same `run_sql` tool on the Serverless Starter SQL warehouse (read-only SELECT, 30 rows shown),
at most 6 tool turns per call, max_tokens 1500, and the same final JSON format
(`{"sql", "answer"}`). Grading runs the final SQL and compares with the gold rows.

| Arm | Config |
| --- | --- |
| A mono | One system prompt: metrics.md + rules.md + schema.md verbatim. Unchanged by tuning. |
| B rag | Chunks of the three reference files; top 8 by `databricks-gte-large-en` embedding, plus every chunk whose metric name or rule heading appears in the question, plus metric rows named by those (one hop). In-memory index. |
| C icm | Plan -> build -> review (`icm/0X_*/CONTEXT.md`). Plan reads metrics.md; build reads schema.md + rules.md + plan.md and keeps the plan's definitions; review reads rules.md + metrics.md and can send one FIX back; build always ends with the final JSON. |
| G1 Genie hand-built | Space `01f1f7571d5b151aa636f45276b390c3`: the 8 tables + one instruction block with metrics.md, rules.md and schema.md verbatim. |
| G2 Genie ICM-built | Space `01f1f75721ec1d02a780ad2fa049cece`, generated by `genie/icm_built/build.py`: 7 measures (with name synonyms), 7 filters, 3 expressions, 7 join specs, table grains, one short instruction. |

Models:
- Claude arms: `dev_blanskiy_icm-claude-sonnet-5-5` (external-model endpoint, Anthropic key),
  model default temperature (Sonnet 5.5 rejects the setting).
- Open model: `databricks-gpt-oss-120b`, temperature 0, for mono and icm.
- Genie arms: the Databricks-managed Genie model (not chosen by us).

Test run: 40 test questions x 2 repeats per arm configuration. Judges (fair-test rules 6
and 7) are not used: every question has gold SQL, so grading is execution accuracy.

## Addendum A: context scale (added after lock, approved by Bruce 14 Dec)

Question: does ICM's routing pay off when the reference is large? The locked reference is
about 1k tokens, so the locked test cannot show it. Everything lives in `addendum/scale/`;
the locked arms, files and results are unchanged.

- Reference: `addendum/scale/reference/`, built by `build_reference.py` (about 36k tokens):
  metrics.md, rules.md and schema.md copied verbatim from `icm/reference/`, plus non-conflicting
  topic files (KPI catalogs by domain, column dictionary, glossary, data quality, access policy,
  reporting calendar, report catalog, geography, lineage, ownership, FAQ) and an index.md.
- Arms (`addendum/scale/agents.py`), same client, tool and limits as the locked arms:
  mono_scale (every file in the system prompt; Anthropic prompt caching tried),
  rag_scale (the locked hybrid retrieval over chunks of all files),
  icm_scale (01_plan reads AGENTS.md + index.md and names at most 3 files; 02_build loads
  those + rules.md + schema.md; 03_review loads rules.md + those). Contracts: `addendum/scale/icm/`.
- Runs: dev 15 x 1 (crash fixes only), then test 40 x 1. Claude cap $20.

## Addendum B: governance (added after lock)

Question: does an ICM hierarchy (one company entry, domain folders, agent folders) keep
several Genie agents consistent and cheap to change, compared with hand-built spaces?
Everything lives in `addendum/governance/`. No Claude.

- Hierarchy: `icm/company/` (net revenue, returns, fiscal year, output rules, schema),
  `icm/domains/finance/`, `icm/domains/sales/`, `icm/agents/<agent>/AGENTS.md`, and a root
  AGENTS.md that routes by purpose. Same rule wording as `icm/reference/`. OWNERS line per file.
- ICM-built: `build_spaces.py icm` walks company > domain > agent and generates
  "GOV ICM <agent>" with the G2 parsers. Hand-built: "GOV hand <agent>", one instruction
  block per space with a pasted copy of the rules the agent needs (`hand/<agent>.md`).
- Measures: rule copies; the fiscal-year change to 1 March rolled out to all agents
  (files, lines, commands) and checked on 3 FY questions; cross-agent consistency on
  shared-metric questions. The original rule is restored afterwards; the 6 spaces stay
  (ids in `addendum/governance/spaces.json`).

## Addendum C: metric views (added after lock, approved by Bruce 14 Dec)

Question: does a Genie Agent built on Unity Catalog metric views, generated from the same ICM
files, match or beat G2? The locked arms are unchanged.

- `genie/metric_view_built/build.py` reads `icm/reference/*.md` with the G2 parsers and creates
  three metric views in `icm_bench.dev_blanskiy_bench` (`g3_lineitem_metrics`,
  `g3_orders_metrics`, `g3_customer_metrics`): measures from metrics.md (definition as comment,
  name synonyms), row-condition metrics as filtered counts, the fiscal-year rule and the segment
  rules as dimensions, the schema joins as a snowflake join tree, schema columns as dimensions.
  The generated SQL is kept in `genie/metric_view_built/views/`.
- Genie space "ICM bench G3 metric views": only the three metric views as data sources, and
  G2's short instruction with the fiscal-year line pointing at the `fiscal_year` dimension and
  the closing line naming `MEASURE()`. No tables, no pasted rules.
- Pages (vocabulary) are not generated: they need an account-level domain and cannot be
  attached to a Genie space; term definitions sit in the metric view comments instead.
- Runs: dev 15 x 1 (crash check, no tuning), then test 40 x 2 with `eval/run_genie.py --arm g3`
  and the same grader.

## Addendum D: AMC, Agent Memory Checkpoints (added after lock, approved by Bruce 18 Dec)

Question: as an agent's notes folder grows, does AMC keep answers right with a flat reading
load, against all notes, the last 20 notes, or an LLM-rewritten summary? The locked arms are
unchanged.

- 200 seeded synthetic notes (`addendum/amc/timeline.py`), 16 rule events. 20 questions asked
  after note 25, 50, 100, 200, with gold SQL for the rules in force and stale SQL for older
  rule values (`questions.py`). 2 repeats.
- Memories rolled up every 10 notes by Claude Sonnet 5.5 (`memory.py`): AMC v1.0 (amc.py
  v1.0.0), AMC v1.1 (ledger by topic, delta only; amc.py from PR #3), plain summary. Gate
  automatic and recorded in `approved_by`.
- Arms: none, window, full, summary, amc, amc_ledger, amc_topics (`run_amc.py`). One SQL call,
  one retry on error, prompt caching on. Budget cap $25. Results: `results/addendum_amc.md`.
- Point-in-time test (approved by Bruce 19 Dec, cap $15): 20 past-date questions per scenario,
  asked after the last note, 2 repeats (`pit_questions.py`). Arms: full, summary,
  summary_history (new summary told to keep a dated rule history), amc_ledger, amc_history
  (script view of the v1.1 ledger with every fact and its valid dates) (`pit_memory.py`,
  `run_pit.py`). Wrong answers graded as today's rule or another period's rule.
