# Addendum E: roll-up cost, Sonnet vs Haiku, live vs batch (added 20 Dec)

Question: how much cheaper and faster can AMC roll-ups get, by using a small model and by
sending many roll-ups at once, without losing memory quality?

## Setup

- The stress timeline from Addendum D: 600 synthetic notes, 16 rules, 50 rule events.
  A roll-up every 10 notes, so 60 roll-ups. Same AMC v1.1 delta prompt as Addendum D.
- **Live chain:** one roll-up at a time. The script checks each delta (amc verify), sends errors
  back for a fix (at most 3 tries), then promotes. Auto gate, recorded as such.
- **Batch:** the 60 first-try prompts the Sonnet live chain produced, sent together. One try
  each, then amc verify on the saved folder state.
- **Judge:** Sonnet 5.5 compares the memory at notes 150, 300, 450 and 600 with the timeline's
  latest decision note per rule (right, stale, missing), and checks decoy notes (proposals,
  claims, one-off lists) are not taken as rules.
- Two routes: the Anthropic API directly (`addendum/amc/rollup_test.py`), and Databricks
  (`addendum/amc/rollup_databricks.py`: serving endpoints for the live chain, one `ai_query`
  statement on a serverless SQL warehouse for the batch).
- Claude list prices per million tokens: Sonnet 5.5 $2 in / $10 out, Haiku 5.5 $0.10 / $0.50.
  Message Batches API: 50% off. Databricks gives no per-token discount for `ai_query`.
  Databricks-hosted Claude was not enabled on this workspace, so the endpoints are external
  models that call the Anthropic API.

## Results: Anthropic API

| Run | Input tok | Output tok | Cost | Time | Passed verify |
| --- | --- | --- | --- | --- | --- |
| Sonnet 5.5, live (baseline) | 368,815 | 77,370 | $1.51 | 499 s | 60/60 first try |
| Sonnet 5.5, Batch API | 368,815 | 78,399 | $0.76 | 93 s | 60/60 |
| Haiku 5.5, live | 409,905 | 138,673 | $0.11 | 586 s | 59/60 first try, 60/60 after 1 retry |
| Haiku 5.5, Batch API | 368,815 | 160,646 | $0.06 | 123 s | 58/60, one try (95% CI 89% to 99%) |

## Results: Databricks

| Run | Input tok | Output tok | Claude cost | Time | Passed verify |
| --- | --- | --- | --- | --- | --- |
| Sonnet 5.5, live through a serving endpoint (baseline) | 372,655 | 56,759 | $1.31 | 402 s | 60/60 first try |
| Haiku 5.5, all 60 in one `ai_query` statement | see note | see note | about $0.12 | 116 s | 60/60, no row errors |

Note: the usage table had logged 39 of the Haiku calls (245,816 in / 108,138 out, $0.08) when it
was read. The prompts are the same as in the API batch run, so the full cost should be close to
that run's tokens at normal price, about $0.12. Warehouse DBUs come from `system.billing.usage`,
which lags; `python -m addendum.amc.rollup_databricks usage` then `report` refreshes them.

## Memory quality (judge)

| Arm | Rule checks | Right | Stale | Decoys adopted |
| --- | --- | --- | --- | --- |
| Addendum D memory (Sonnet, endpoint, older prompt run) | 32 | 30 | 2 | 0 of 16 |
| Sonnet live, API | 61 | 61 | 0 | 0 of 25 |
| Haiku live, API | 61 | 61 | 0 | 0 of 25 |
| Sonnet live, Databricks | 61 | 61 | 0 | 0 of 25 |

Paired test, Sonnet vs Haiku live chains: no rule where only one was right (exact McNemar p = 1.0).

## Improvement statistics

| Change | Cost | Wall time |
| --- | --- | --- |
| Batch API instead of live (Sonnet) | 2.0x less | 5.4x faster |
| Haiku instead of Sonnet (live) | 14x less | 0.85x (a little slower) |
| Haiku + Batch API vs Sonnet live | 25x less | 4.1x faster |
| Haiku in one `ai_query` vs Sonnet live, on Databricks | about 11x less | 3.5x faster |

## What it shows

- Batch halves the price and cuts wall time by about 5x at the same pass rate.
- Haiku 5.5 kept every rule right, like Sonnet, at a fraction of the price.
- Verify carries the small model. Haiku failed verify 3 times in 120 tries; each failure was
  caught by the script, and a retry fixed it in the live chain.

## What it does not show

- One folder's roll-ups depend on each other, so a live chain cannot run as one batch. The batch
  runs reused prompts from the Sonnet chain. They measure the gain for independent roll-ups:
  many folders overnight, backfills, replays of history.
- Haiku chose the same fact ops as Sonnet only 42% of the time (Jaccard on op, topic, key), and
  wrote about twice the output. Both reached the same final rules here; a messier domain may differ.
- One synthetic timeline, one run per arm. The judge is a model.
- Run cost for the whole addendum: about $4 of Claude spend, plus a few minutes of a small
  serverless warehouse.
