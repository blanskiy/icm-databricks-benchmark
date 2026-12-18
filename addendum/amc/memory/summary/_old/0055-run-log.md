# Run log, 2026-03-20

Attendees: Tom, Raj.

- One query timed out at 19 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 19 minutes idle, as configured.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 3 | 5,893,132 | 6.7 |
| dq_checks | RETRY OK | 15 | 6,472,341 | 3.6 |
| express_kpis | SKIPPED | 20 | 2,265,762 | 2.3 |
| customer_sync | OK | 36 | 535,676 | 9.0 |
| priority_list | OK | 22 | 2,505,093 | 3.5 |
| late_lines_report | OK | 8 | 2,136,376 | 3.1 |
| returns_check | SKIPPED | 12 | 1,666,152 | 2.1 |
