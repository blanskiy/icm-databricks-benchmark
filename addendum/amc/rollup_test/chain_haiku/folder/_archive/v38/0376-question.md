# Questions from users, 2027-06-14

Attendees: Dana, Omar.

- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Dana: what does AOV mean? Answered with the definition in metrics.md.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 4 | 5,157,841 | 3.1 |
| express_kpis | OK | 35 | 315,627 | 9.0 |
| priority_list | SKIPPED | 5 | 6,633,913 | 5.4 |
| late_lines_report | RETRY OK | 26 | 7,594,282 | 4.0 |
| region_rollup | SKIPPED | 4 | 974,317 | 5.6 |
| orders_extract | OK | 9 | 4,942,245 | 6.1 |
| revenue_daily | OK | 34 | 4,374,385 | 1.4 |
