# Questions from users, 2027-09-06

Attendees: Ken, Priya.

- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Ken is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 27 | 3,089,293 | 7.7 |
| region_rollup | OK | 28 | 8,093,050 | 6.7 |
| customer_sync | SKIPPED | 8 | 8,791,136 | 3.9 |
| dq_checks | OK | 7 | 4,735,138 | 1.3 |
| orders_extract | OK | 11 | 8,687,802 | 9.1 |
| revenue_daily | OK | 32 | 8,755,685 | 5.5 |
