# Ad hoc requests, 2026-07-06

Attendees: Ana, Raj.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 23 | 2,125,424 | 5.4 |
| revenue_daily | RETRY OK | 25 | 3,164,170 | 4.9 |
| region_rollup | OK | 20 | 1,245,808 | 2.0 |
| dashboard_refresh | OK | 1 | 8,654,134 | 8.6 |
| priority_list | RETRY OK | 18 | 7,394,390 | 0.7 |
| returns_check | SKIPPED | 35 | 7,569,805 | 3.3 |
| customer_sync | OK | 29 | 7,088,761 | 1.3 |
