# Questions from users, 2026-04-28

Attendees: Priya, Omar.

- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 27 | 694,662 | 5.7 |
| late_lines_report | OK | 9 | 3,145,986 | 0.8 |
| customer_sync | SKIPPED | 22 | 8,294,007 | 6.3 |
| returns_check | SKIPPED | 33 | 1,878,516 | 0.3 |
| priority_list | OK | 37 | 8,050,289 | 5.0 |
| dashboard_refresh | SKIPPED | 14 | 4,493,808 | 5.8 |
| region_rollup | OK | 16 | 4,469,298 | 7.9 |
