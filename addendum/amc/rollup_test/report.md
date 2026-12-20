# Roll-up test (Addendum E): Sonnet 5.5 vs Haiku 5.5, normal vs Batch API

Stress timeline: 600 notes, 60 roll-ups, AMC v1.1 delta prompt. Costs at Anthropic list price per million tokens: Sonnet 5.5 $2 in / $10 out, Haiku 5.5 $0.10 / $0.50. Batch API: 50% off.

## Sequential chains (normal API)

| Arm | Roll-ups | Promoted | First-try verify pass | Retries | Input tok | Output tok | Cost | Cost if batch | Time total | p50 / p95 per roll-up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet_endpoint_addendum_d | 60 | - | - | - | 351,598 | 41,987 | $1.12 | - | 299 s | 4.5 / 7.7 s |
| chain_sonnet | 60 | 60 | 60 | 0 | 368,815 | 77,370 | $1.51 | $0.756 | 499 s | 7.7 / 14.5 s |
| chain_haiku | 60 | 60 | 59 | 1 | 409,905 | 138,673 | $0.11 | $0.055 | 586 s | 9.3 / 15.0 s |

## Batch API (the 60 Sonnet-chain roll-up prompts, one try each)

| Model | Requests | Verify pass, one try | Cost (batch) | Same tokens, normal price | Batch wall time |
| --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-5 | 60 | 60 (94% to 100%) | $0.761 | $1.522 | 93 s |
| claude-haiku-5-5 | 60 | 58 (89% to 99%) | $0.059 | $0.117 | 123 s |

Haiku and Sonnet chose the same fact ops (op, topic, key) 42% of the time (Jaccard).

## Memory quality (Sonnet 5.5 judge vs the timeline's decision notes)

| Arm | Rule checks | Right | Stale | Missing | Right rate (95% CI) | Decoys adopted |
| --- | --- | --- | --- | --- | --- | --- |
| sonnet_endpoint_addendum_d | 32 | 30 | 2 | 0 | 94% (80% to 98%) | 0 of 16 |
| chain_sonnet | 61 | 61 | 0 | 0 | 100% (94% to 100%) | 0 of 25 |
| chain_haiku | 61 | 61 | 0 | 0 | 100% (94% to 100%) | 0 of 25 |

Paired test, Sonnet chain vs Haiku chain (61 rule checks): Sonnet right where Haiku was not 0, the other way 0, exact McNemar p = 1.0.
