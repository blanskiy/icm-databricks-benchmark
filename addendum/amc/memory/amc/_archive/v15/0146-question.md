# Questions from users, 2026-07-27

Attendees: Omar, Sofia.

- Q from Omar: what does AOV mean? Answered with the definition in metrics.md.
- Q from Omar: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Sofia will pair with Omar on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | RETRY OK | 18 | 1,932,288 | 7.9 |
| late_lines_report | OK | 2 | 40,347 | 6.5 |
| orders_extract | OK | 38 | 4,707,311 | 5.8 |
| returns_check | OK | 6 | 2,890,522 | 8.8 |
| priority_list | OK | 35 | 3,256,595 | 6.7 |
| revenue_daily | OK | 16 | 567,039 | 4.9 |
| dashboard_refresh | RETRY OK | 18 | 4,975,408 | 2.8 |
