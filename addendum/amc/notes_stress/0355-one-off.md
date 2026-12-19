# Ad hoc requests, 2027-05-14

Attendees: Raj, Ken.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 12 | 2,645,790 | 1.6 |
| revenue_daily | OK | 37 | 4,982,819 | 5.0 |
| express_kpis | SKIPPED | 20 | 8,670,355 | 7.8 |
| dq_checks | OK | 32 | 236,064 | 6.5 |
| orders_extract | RETRY OK | 33 | 2,195,879 | 3.6 |
| region_rollup | RETRY OK | 26 | 2,845,838 | 7.6 |
