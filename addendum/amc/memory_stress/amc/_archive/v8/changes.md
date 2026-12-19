# Changes in checkpoint v8

Risk: **review**

Rolls up 10 files, through 0080. checkpoint.md is about 608 of 2000 tokens.

## Added (1)
- F075: An urgent order is an order with o_orderpriority '1-URGENT'. No other priority counts (defined by customer service). (0080-service-urgent-orders.md)

## Changed (8)
- F001: was 'Region in analyses is the customer's region, not the supplier's (per rules.md).', now 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed 2026-04-17.' (0001-question.md, 0075-question.md)
- F002: was 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key.', now 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed 2026-04-17.' (0001-question.md, 0075-question.md)
- F004: was 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used.', now 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed 2026-04-17.' (0001-question.md, 0075-question.md)
- F005: was 'Analysts have read-only access to the gold schema. Write access requests are denied. Read access to samples.tpch is granted through the analysts group.', now 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-04-23). Read access to samples.tpch is granted through the analysts group.' (0002-access.md, 0074-access.md, 0079-access.md)
- F011: was 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed 2026-04-03.', now 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-04-21.' (0008-one-off.md, 0009-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md)
- F013: was 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again 2026-04-03 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).', now 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-04-21 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).' (0008-one-off.md, 0049-one-off.md, 0065-one-off.md, 0070-sales-express-fob-revert.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md)
- F014: was 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs and do NOT change the priority account rule.', now 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs (latest 2026-04-21) and do NOT change the priority account rule.' (0008-one-off.md, 0036-one-off.md, 0049-one-off.md, 0057-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md)
- F015: was 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception.', now 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (again requested 2026-04-21, still no rule change).' (0009-one-off.md, 0077-one-off.md)

## Superseded (0)
- none

## Dropped (3)
- F072: Planning note 2026-04-13: review of alerting thresholds, backlog grooming, data dictionary idea, possible 2 AM nightly job move (undecided), forecast view wish, routine read access grant to samples.tpch, job runs. No rule decided.. Why: routine, no lasting effect
- F073: Planning note 2026-04-14: undecided 2 AM nightly job move, forecast view wish, backlog grooming, regional dashboard layout work, job runs. No rule decided.. Why: routine, no lasting effect
- F074: Run log 2026-04-22: row counts match, one test query timed out, data quality check passed, job cost within limit.. Why: routine, no lasting effect
