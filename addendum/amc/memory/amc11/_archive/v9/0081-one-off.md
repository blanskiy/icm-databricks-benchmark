# Ad hoc requests, 2026-04-27

Attendees: Ana, Dana.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Nightly revenue job ran in 37 minutes. 3349611 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 15 | 3,906,352 | 4.5 |
| dq_checks | SKIPPED | 40 | 5,770,270 | 0.6 |
| customer_sync | OK | 7 | 5,882,487 | 9.1 |
| express_kpis | OK | 8 | 1,524,342 | 6.3 |
