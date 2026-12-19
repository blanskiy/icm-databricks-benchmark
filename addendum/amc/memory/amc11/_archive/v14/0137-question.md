# Questions from users, 2026-07-14

Attendees: Ken, Mia.

- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Mia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 5 | 5,817,764 | 6.1 |
| orders_extract | OK | 1 | 7,519,945 | 1.1 |
| express_kpis | RETRY OK | 38 | 6,564,935 | 3.7 |
| late_lines_report | RETRY OK | 13 | 3,773,318 | 5.0 |
| customer_sync | OK | 2 | 5,650,622 | 8.9 |
| returns_check | RETRY OK | 3 | 4,672,583 | 3.5 |
| dq_checks | OK | 22 | 5,989,876 | 8.4 |
