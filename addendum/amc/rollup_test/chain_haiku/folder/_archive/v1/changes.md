# Changes in checkpoint v1

Risk: **low**

Rolls up 10 notes, through 0010. 13 ops. Topics touched: express_shipping, other_rules, priority_accounts, region_groups, rounding_output, team_ops. checkpoint.md is about 625 of 2000 tokens.

## New topics (0)
- none

## Added (12)
- F0001 region_groups/region_basis: Region comes from the customer's location, not the supplier's (per rules.md). (0001-question.md, 0003-question.md, 0005-question.md, 0006-question.md)
- F0002 region_groups/egypt: Egypt: follow the nation table as it is. No change to its MIDDLE EAST or AFRICA group. (0008-one-off.md, 0009-one-off.md)
- F0003 other_rules/gross_margin_basis: Gross margin is net of returns. It follows the net revenue definition. (0001-question.md, 0003-question.md, 0005-question.md, 0006-question.md)
- F0004 other_rules/top_n_ranking: Top-N lists (e.g. top 10 nations): order by the metric; break ties by key. (0001-question.md, 0003-question.md, 0005-question.md, 0006-question.md)
- F0005 other_rules/date_basis: Ship date and order date give different results. Dashboards can differ for this reason. State which date basis a figure uses. (0001-question.md, 0003-question.md)
- F0006 other_rules/currency: Do not convert currency. Report revenue in dollars. (0008-one-off.md, 0009-one-off.md)
- F0007 express_shipping/question.ship_as_express: Open question: whether SHIP counts as express. No decision. Keep the current rule. (0008-one-off.md)
- F0008 priority_accounts/balance_6000_list: One-off marketing list of customers with balance over 6,000 (2026-01-14). This does NOT define priority accounts. (0008-one-off.md)
- F0009 rounding_output/one_off_3_decimals: One-time audit sample report used 3 decimals. The normal rounding rule is unchanged. (0009-one-off.md)
- F0010 team_ops/access.gold_schema: Analysts are read-only on the gold schema. Write access was denied. (0002-access.md, 0004-access.md)
- F0011 team_ops/access.samples_tpch: Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia). (0002-access.md, 0004-access.md, 0007-planning.md, 0008-one-off.md)
- F0012 team_ops/dashboard_sp_rotation: Dashboard service principal secret was rotated. The old secret is disabled. (0001-question.md, 0002-access.md, 0004-access.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (1)
- 0010-run-log.md: Routine run log: job timings, DQ pass, one retry, no rule change.
