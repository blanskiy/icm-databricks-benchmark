# Questions from users, 2026-04-17

Attendees: Tom, Ana.

- Q from Tom: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Tom: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 38 | 2,117,659 | 9.3 |
| dashboard_refresh | SKIPPED | 26 | 4,160,805 | 7.2 |
| region_rollup | OK | 30 | 2,783,040 | 1.7 |
| orders_extract | RETRY OK | 29 | 3,338,332 | 8.8 |
| customer_sync | OK | 13 | 6,739,545 | 8.9 |
| priority_list | RETRY OK | 33 | 3,162,654 | 5.9 |
| revenue_daily | OK | 12 | 7,112,305 | 7.9 |
