# Run log, 2027-03-18

Attendees: Priya, Dana.

- Nightly revenue job ran in 9 minutes. 3829317 rows written. No errors.
- One query timed out at 9 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 9 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- Q from Dana: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 40 | 5,094,282 | 2.4 |
| region_rollup | SKIPPED | 17 | 8,315,667 | 7.6 |
| late_lines_report | OK | 40 | 233,135 | 6.9 |
| dq_checks | SKIPPED | 31 | 4,989,281 | 0.4 |
| express_kpis | OK | 33 | 4,443,813 | 4.0 |
