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
- Grading: run the agent's SQL and the gold SQL. Compare result sets, order-insensitive, numbers rounded to 2 places.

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

None yet.
