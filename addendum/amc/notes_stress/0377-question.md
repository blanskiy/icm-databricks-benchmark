# Questions from users, 2027-06-15

Attendees: Dana, Mia.

- Q from Dana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Dana: why do two dashboards differ? One used ship date, one order date. Explained.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 13 | 5,533,957 | 8.9 |
| late_lines_report | RETRY OK | 37 | 7,828,933 | 2.5 |
| region_rollup | OK | 22 | 7,003,933 | 4.2 |
| dashboard_refresh | RETRY OK | 7 | 3,317,023 | 4.3 |
