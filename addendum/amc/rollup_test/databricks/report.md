# Roll-up test on Databricks: statistics of improvement

600 notes, 60 roll-ups, AMC v1.1 delta prompt. Every model call went through Databricks Model Serving. Before = Sonnet 5.5, one roll-up at a time. After = Haiku 5.5, and all 60 roll-ups in one ai_query statement on a serverless SQL warehouse. Claude cost at list price: Sonnet 5.5 $2 in / $10 out, Haiku 5.5 $0.10 / $0.50 per million tokens. Databricks has no per-token discount for ai_query; the gain there is time.

## Headline

- Wall time, Sonnet chain / Haiku ai_query batch: **3.5x**
- Claude cost, Sonnet chain / Haiku ai_query batch: **16.7x**

## Chains through serving endpoints (verify, retry up to 3 tries)

| Model | Roll-ups | Promoted | First-try pass (95% CI) | Calls | Input tok | Output tok | Claude cost | Time | p50 / p95 per roll-up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-5 | 60 | 60 | 60 (94% to 100%) | 60 | 372,655 | 56,759 | $1.313 | 402 s | 6.7 / 9.9 s |

## ai_query batch (the 60 Sonnet-chain prompts in one statement, one try each)

| Model | Rows | Errors | Verify pass (95% CI) | Wall time | Claude cost |
| --- | --- | --- | --- | --- | --- |
| claude-haiku-5-5 | 60 | 0 | 60 (94% to 100%) | 116 s | $0.079 |

## Memory quality (Sonnet 5.5 judge vs the timeline's decision notes)

| Arm | Rule checks | Right | Stale | Missing | Right rate (95% CI) | Decoys adopted |
| --- | --- | --- | --- | --- | --- | --- |
| chain_db_sonnet | 61 | 61 | 0 | 0 | 100% (94% to 100%) | 0 of 25 |

## Databricks spend in the run window (system.billing, list price)

| Product | SKU | DBU | USD |
| --- | --- | --- | --- |

Read at 2026-12-20T17:10:37+00:00. Window starts 2026-12-20T16:59:49+00:00 (billing is hourly, so the first hour may hold other work).
