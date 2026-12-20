# Questions from users, 2027-11-12

Attendees: Tom, Sofia.

- Q from Tom: what does AOV mean? Answered with the definition in metrics.md.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- One query timed out at 39 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 38 | 3,555,352 | 6.0 |
| priority_list | OK | 29 | 4,822,357 | 0.3 |
| orders_extract | RETRY OK | 38 | 5,192,204 | 0.6 |
| dashboard_refresh | OK | 22 | 8,321,892 | 9.1 |
| revenue_daily | OK | 37 | 5,137,865 | 9.4 |
