# Questions from users, 2027-01-07

Attendees: Raj, Lee.

- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Raj: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 10 | 6,343,479 | 9.1 |
| returns_check | OK | 14 | 256,436 | 3.1 |
| dashboard_refresh | SKIPPED | 36 | 6,647,091 | 6.8 |
| orders_extract | SKIPPED | 15 | 6,281,083 | 9.4 |
| customer_sync | OK | 24 | 3,761,508 | 8.7 |
