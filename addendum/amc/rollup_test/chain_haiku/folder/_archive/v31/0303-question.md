# Questions from users, 2027-03-03

Attendees: Omar, Tom.

- Q from Omar: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Tom will pair with Omar on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 30 | 4,462,042 | 4.7 |
| late_lines_report | OK | 25 | 5,230,597 | 1.1 |
| returns_check | OK | 28 | 3,974,551 | 9.1 |
| dq_checks | OK | 22 | 4,939,290 | 6.4 |
| dashboard_refresh | OK | 37 | 1,438,605 | 6.8 |
| priority_list | OK | 4 | 6,992,191 | 7.7 |
| express_kpis | RETRY OK | 5 | 8,690,896 | 9.3 |
