# Questions from users, 2026-06-30

Attendees: Lee, Priya.

- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 4 | 6,204,508 | 6.6 |
| dashboard_refresh | OK | 20 | 3,274,031 | 3.9 |
| orders_extract | OK | 30 | 3,558,487 | 5.7 |
| revenue_daily | OK | 19 | 4,193,218 | 3.9 |
| customer_sync | OK | 14 | 5,484,231 | 7.3 |
| dq_checks | OK | 3 | 1,293,539 | 1.0 |
| region_rollup | SKIPPED | 4 | 2,656,175 | 0.9 |
