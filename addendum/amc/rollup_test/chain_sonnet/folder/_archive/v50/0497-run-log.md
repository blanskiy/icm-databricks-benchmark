# Run log, 2027-11-30

Attendees: Tom, Priya.

- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 24 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Backlog grooming done. 2 items closed, 6 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 28 | 4,635,758 | 5.2 |
| late_lines_report | OK | 37 | 1,042,955 | 3.8 |
| orders_extract | OK | 8 | 6,291,000 | 8.3 |
| region_rollup | OK | 34 | 3,154,715 | 2.7 |
