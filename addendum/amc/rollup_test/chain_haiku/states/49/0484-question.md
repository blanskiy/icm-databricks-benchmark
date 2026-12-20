# Questions from users, 2027-11-11

Attendees: Raj, Omar.

- Q from Raj: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- One query timed out at 32 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 30 | 5,585,979 | 7.5 |
| orders_extract | OK | 36 | 4,012,028 | 0.6 |
| region_rollup | OK | 14 | 4,727,038 | 2.1 |
| revenue_daily | SKIPPED | 19 | 1,064,288 | 8.4 |
| late_lines_report | OK | 32 | 3,380,179 | 1.5 |
| priority_list | OK | 1 | 6,083,649 | 2.1 |
| returns_check | OK | 13 | 8,924,919 | 5.3 |
