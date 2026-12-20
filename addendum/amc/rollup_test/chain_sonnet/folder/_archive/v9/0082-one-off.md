# Ad hoc requests, 2026-04-28

Attendees: Lee, Mia.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | RETRY OK | 21 | 4,114,360 | 6.3 |
| region_rollup | OK | 10 | 4,586,604 | 1.1 |
| revenue_daily | OK | 37 | 3,521,030 | 0.8 |
| late_lines_report | RETRY OK | 18 | 4,556,981 | 9.3 |
| returns_check | OK | 8 | 3,735,096 | 4.6 |
