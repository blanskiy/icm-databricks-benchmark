# Changes in checkpoint v2

Risk: **low**

Rolls up 10 notes, through 0020. 12 ops. Topics touched: orders, other_rules, team_ops. checkpoint.md is about 430 of 2000 tokens.

## New topics (0)
- none

## Added (6)
- F0001 team_ops/gold_schema_access: Analysts have read-only access to the gold schema. Write access was denied. (0011-standup.md)
- F0002 team_ops/samples_tpch_access: Dana has read access to samples.tpch through the analysts group. (0013-one-off.md)
- F0003 other_rules/currency: No currency conversion. Report revenue in dollars only, not euros. (0013-one-off.md)
- F0004 other_rules/region_basis: Region is the customer's region, not the supplier's. (0018-question.md)
- F0005 other_rules/top_n_ordering: For top N lists, order by the metric. Break ties by key. (0018-question.md)
- F0006 orders/large_order: Large order: o_totalprice > 300000. (0020-sales-large-orders.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (6)
- 0012-one-off.md: One-off requests and job runs. Rules unchanged. Egypt follows the nation table, the 6,000 balance list is a one-off, 3 decimals is a one-off, and no decision on SHIP.
- 0014-run-log.md: Routine run log. No lasting rule or fact.
- 0015-run-log.md: Routine run log. The service principal rotation is not needed to answer SQL questions.
- 0016-run-log.md: Routine run log. The AOV question was answered from metrics.md, with no new rule.
- 0017-one-off.md: One-off requests only. Rules unchanged.
- 0019-one-off.md: One-off requests only. Rules unchanged. No decision on SHIP.
