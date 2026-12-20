# Questions from users, 2027-11-18

Attendees: Priya, Tom.

- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 34 | 8,582,952 | 0.2 |
| customer_sync | SKIPPED | 35 | 2,378,310 | 2.5 |
| revenue_daily | RETRY OK | 20 | 4,961,801 | 9.0 |
| orders_extract | RETRY OK | 17 | 7,271,314 | 1.8 |
| late_lines_report | RETRY OK | 15 | 6,730,733 | 5.6 |
| dashboard_refresh | OK | 38 | 6,424,202 | 2.2 |
| express_kpis | RETRY OK | 16 | 8,059,319 | 1.6 |
