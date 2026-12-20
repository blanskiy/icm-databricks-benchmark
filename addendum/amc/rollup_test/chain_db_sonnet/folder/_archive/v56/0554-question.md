# Questions from users, 2028-02-17

Attendees: Mia, Omar.

- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Mia: what does AOV mean? Answered with the definition in metrics.md.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 20 | 7,078,610 | 4.6 |
| express_kpis | OK | 34 | 7,468,295 | 9.4 |
| priority_list | SKIPPED | 16 | 2,283,725 | 2.5 |
| dashboard_refresh | OK | 32 | 7,151,342 | 9.1 |
| late_lines_report | OK | 15 | 1,168,978 | 4.4 |
