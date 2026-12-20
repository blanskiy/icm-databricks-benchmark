# Questions from users, 2027-03-25

Attendees: Priya, Sofia.

- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 18 | 2,119,092 | 1.9 |
| customer_sync | OK | 27 | 1,312,361 | 2.0 |
| express_kpis | OK | 18 | 4,837,685 | 2.4 |
| dq_checks | OK | 38 | 6,859,998 | 6.3 |
| returns_check | SKIPPED | 2 | 832,205 | 1.1 |
| dashboard_refresh | RETRY OK | 4 | 6,191,893 | 4.0 |
| orders_extract | SKIPPED | 21 | 5,632,291 | 8.1 |
