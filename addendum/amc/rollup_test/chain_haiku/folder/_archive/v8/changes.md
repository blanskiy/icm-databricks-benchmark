# Changes in checkpoint v8

Risk: **low**

Rolls up 10 notes, through 0080. 10 ops. Topics touched: orders. checkpoint.md is about 939 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0026 orders/urgent_order: Urgent order = order with o_orderpriority = '1-URGENT' (SQL: o_orderpriority = '1-URGENT'). No other o_orderpriority value counts as urgent. (0080-service-urgent-orders.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (9)
- 0071-planning.md: Routine planning and job table. Samples.tpch access is already recorded in team_ops; no new rule.
- 0072-planning.md: Routine planning and job table. Nightly job move is undecided; no rule change.
- 0073-one-off.md: One-off balance-over-4,000 list does not define priority accounts. Euro and SHIP points repeat existing rules (other_rules.currency, question.ship_as_express).
- 0074-access.md: Access requests and dashboard secret rotation are already in team_ops. Orders extract retry was a network blip.
- 0075-question.md: Answers repeat existing rules: top_n_ranking, region_groups.region_basis, other_rules.date_basis, other_rules.gross_margin_basis.
- 0076-one-off.md: Euro request, calendar-vs-fiscal slide fix (no rule change), one-off balance list, SHIP still undecided. Nothing new.
- 0077-one-off.md: One-off balance-over-9,000 list, one-time 3-decimal audit report (normal rounding unchanged), and repeated gross margin answer. Nothing new.
- 0078-run-log.md: Run log: row count checks, a test query timeout, DQ pass and cost note. No lasting business rule.
- 0079-access.md: Write access to gold schema denied again (already in team_ops.access.gold_schema). Secret rotation already recorded.
