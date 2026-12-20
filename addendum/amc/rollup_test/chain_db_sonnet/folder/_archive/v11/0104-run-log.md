# Run log, 2026-05-28

Attendees: Omar, Lee.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 7 minutes. 5003373 rows written. No errors.
- One query timed out at 7 minutes. It was a test query, not a scheduled job.
- Lee is out on Friday. Omar covers the morning checks.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 28 | 8,661,578 | 1.0 |
| customer_sync | RETRY OK | 4 | 561,496 | 1.0 |
| dq_checks | OK | 27 | 8,971,611 | 9.0 |
| late_lines_report | OK | 8 | 3,482,519 | 7.3 |
