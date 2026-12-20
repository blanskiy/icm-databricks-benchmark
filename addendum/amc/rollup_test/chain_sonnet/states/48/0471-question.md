# Questions from users, 2027-10-25

Attendees: Sofia, Ana.

- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: can we show top 10 nations? Yes, order by metric, ties by key.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | RETRY OK | 29 | 4,470,750 | 0.5 |
| orders_extract | OK | 7 | 2,345,797 | 8.0 |
| late_lines_report | OK | 21 | 1,962,428 | 7.8 |
| dashboard_refresh | OK | 39 | 3,129,735 | 3.9 |
| priority_list | OK | 40 | 1,838,049 | 1.3 |
| region_rollup | OK | 32 | 1,375,631 | 5.4 |
| dq_checks | OK | 21 | 1,595,699 | 8.9 |
