# Questions from users, 2028-04-06

Attendees: Ana, Dana.

- Q from Dana: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 4 | 5,237,817 | 7.3 |
| region_rollup | OK | 13 | 2,689,892 | 2.6 |
| revenue_daily | OK | 11 | 1,344,551 | 2.3 |
| dq_checks | OK | 13 | 326,052 | 2.2 |
| late_lines_report | RETRY OK | 12 | 8,686,581 | 7.0 |
| dashboard_refresh | OK | 15 | 5,520,905 | 8.7 |
