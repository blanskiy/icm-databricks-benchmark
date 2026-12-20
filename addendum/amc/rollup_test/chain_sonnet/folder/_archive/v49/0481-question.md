# Questions from users, 2027-11-08

Attendees: Lee, Priya.

- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 8 | 8,932,078 | 8.3 |
| dq_checks | OK | 33 | 2,752,586 | 4.1 |
| returns_check | RETRY OK | 26 | 1,921,235 | 7.7 |
| priority_list | RETRY OK | 25 | 7,814,657 | 9.5 |
| late_lines_report | OK | 9 | 6,909,795 | 3.7 |
| customer_sync | OK | 16 | 4,321,860 | 1.2 |
