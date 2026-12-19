# Changes in checkpoint v1

Risk: **low**

Rolls up 10 notes, through 0010. 8 ops. Topics touched: other_rules, region_groups, team_ops. checkpoint.md is about 376 of 3000 tokens.

## New topics (0)
- none

## Added (5)
- F0001 other_rules/region.basis: Region is the customer's region (customer nation to region), not the supplier's. (0001-one-off.md, 0002-question.md)
- F0002 other_rules/currency: Do not convert currency. Always answer revenue in dollars, even if a partner asks for euros. (0001-one-off.md, 0006-one-off.md, 0007-one-off.md, 0009-run-log.md)
- F0003 other_rules/gross_margin: Gross margin follows the net revenue definition (see net_revenue topic). (0002-question.md)
- F0004 region_groups/nation_table.as_is: Map nations to regions exactly as in the nation table, with no manual overrides. For example, Egypt stays where the nation table puts it, not moved between MIDDLE EAST and AFRICA. (0006-one-off.md, 0007-one-off.md)
- F0005 team_ops/access.analysts: The analysts group has read-only access to the gold schema (write access denied). Read access to samples.tpch is granted through the analysts group. (0004-run-log.md, 0008-access.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (3)
- 0003-run-log.md: Routine run log: DQ passed, job cost and standup length. No lasting rule.
- 0005-standup.md: Routine standup: demo date, cover schedule, reminders. No lasting rule.
- 0010-run-log.md: Routine run log: retry after a network blip, job cost, row counts. No lasting rule.
