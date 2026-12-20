# Questions from users, 2027-08-23

Attendees: Sofia, Omar.

- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.
- Nightly revenue job ran in 47 minutes. 5453388 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 39 | 2,950,177 | 9.5 |
| priority_list | SKIPPED | 32 | 4,400,238 | 0.2 |
| late_lines_report | OK | 2 | 5,115,812 | 2.2 |
| customer_sync | RETRY OK | 22 | 4,993,245 | 5.7 |
