# Questions from users, 2026-08-18

Attendees: Priya, Raj.

- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- One query timed out at 32 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 14 | 4,285,623 | 6.3 |
| region_rollup | OK | 20 | 5,490,600 | 7.7 |
| late_lines_report | OK | 5 | 2,639,871 | 3.1 |
| dq_checks | SKIPPED | 31 | 3,880,318 | 9.2 |
| returns_check | RETRY OK | 35 | 1,949,170 | 1.5 |
| dashboard_refresh | RETRY OK | 22 | 7,936,461 | 1.0 |
