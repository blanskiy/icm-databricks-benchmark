# Changes in checkpoint v11

Risk: **review**

Rolls up 10 notes, through 0110. 11 ops. Topics touched: products, team_ops. checkpoint.md is about 898 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0024 team_ops/samples_tpch_access_ana: Ana was granted read access to samples.tpch through the analysts group. (0102-access.md)
- F0027 products/premium_brands: Premium brands: p_brand IN ('Brand#11','Brand#22'). (0110-product-premium-brands.md)

## Updated (2)
- team_ops/samples_tpch_access_tom: was 'Tom was granted read access to samples.tpch through the analysts group.' [F0020], now 'Tom was granted read access to samples.tpch through the analysts group. Tom's write access to the gold schema was denied (read-only for analysts).' [F0025]. Why: Note 0102 records that Tom's gold schema write request was denied. (0102-access.md)
- team_ops/samples_tpch_access_sofia: was 'Sofia was granted read access to samples.tpch through the analysts group. Dana's write access to the gold schema was denied (read-only for analysts).' [F0022], now 'Sofia was granted read access to samples.tpch through the analysts group. Write access to the gold schema was denied for Dana and for Sofia (read-only for analysts).' [F0026]. Why: Note 0108 records that Sofia's gold schema write request was denied. (0108-standup.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0101-question.md: Q&A and job runs only. The one-time 3-decimal report does not change the rounding rule.
- 0103-planning.md: Only undecided ideas and routine job runs. No decision.
- 0104-run-log.md: Routine run log.
- 0105-run-log.md: Routine run log.
- 0106-planning.md: Undecided ideas and routine job runs only.
- 0107-one-off.md: One-off requests. No rule changes; the notes restate existing rules.
- 0109-one-off.md: One-off requests. SHIP as express was not decided, so the current rule stands.
