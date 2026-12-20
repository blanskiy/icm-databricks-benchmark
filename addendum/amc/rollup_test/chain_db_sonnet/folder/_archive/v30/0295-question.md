# Questions from users, 2027-02-19

Attendees: Tom, Ken.

- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ken: is the region the customer's or the supplier's? Customer's, per rules.md.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 13 | 7,575,965 | 3.1 |
| late_lines_report | OK | 1 | 5,248,481 | 9.1 |
| customer_sync | RETRY OK | 20 | 131,588 | 7.8 |
| region_rollup | SKIPPED | 37 | 4,794,925 | 9.4 |
