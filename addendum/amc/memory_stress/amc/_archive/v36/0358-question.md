# Questions from users, 2027-05-19

Attendees: Tom, Omar.

- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Tom: what does AOV mean? Answered with the definition in metrics.md.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Tom: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 5 | 7,474,702 | 3.5 |
| returns_check | OK | 25 | 5,833,961 | 7.9 |
| express_kpis | OK | 14 | 8,319,524 | 4.9 |
| region_rollup | SKIPPED | 15 | 5,079,521 | 4.9 |
| late_lines_report | OK | 24 | 437,824 | 1.1 |
