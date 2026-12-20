# Questions from users, 2027-02-12

Attendees: Omar, Dana.

- Q from Dana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: what does AOV mean? Answered with the definition in metrics.md.
- Q from Dana: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Audit log review done. No unusual access this week.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 38 | 2,112,272 | 6.9 |
| late_lines_report | OK | 37 | 8,726,075 | 0.9 |
| orders_extract | OK | 13 | 500,235 | 4.4 |
| revenue_daily | RETRY OK | 30 | 6,969,963 | 0.8 |
| returns_check | RETRY OK | 16 | 7,521,860 | 3.0 |
| dq_checks | OK | 4 | 5,564,853 | 8.3 |
