# Changes in checkpoint v2

Risk: **review**

Rolls up 10 notes, through 0020. 10 ops. Topics touched: orders, team_ops. checkpoint.md is about 672 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0014 orders/large_order: Large order = order with o_totalprice over 300000 (SQL: o_totalprice > 300000). Use for every large-orders question. (0020-sales-large-orders.md)

## Updated (1)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia).' [F0011], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana).' [F0013]. Why: Dana was granted read access to samples.tpch through the analysts group on 2026-01-21. (0013-one-off.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0011-standup.md: Standup and job-run logs. Gold-schema write denial is already in team_ops access.gold_schema.
- 0012-one-off.md: Repeats existing facts: Egypt mapping, calendar-year slide fix (no rule change), balance-6000 list (not a rule), 3-decimal audit report, SHIP question still open.
- 0014-run-log.md: Run log. SHIP-as-express question still undecided; current rule already recorded.
- 0015-run-log.md: Run log. Dashboard service principal rotation already recorded in team_ops.
- 0016-run-log.md: Run log and an AOV definition pointer to metrics.md. The definition is not in this note, so nothing to record.
- 0017-one-off.md: Repeats existing facts: Egypt mapping, balance-6500 list (not a rule), 3-decimal audit report, calendar-year slide fix, SHIP still open.
- 0018-question.md: Q&A repeating existing rules: customer region basis, top-N tie-break, ship vs order date. AOV definition is in metrics.md, not in this note.
- 0019-one-off.md: Repeats existing facts: 3-decimal audit report, Egypt mapping, SHIP still open. Demo date is not a business rule.
