# Run log, 2026-07-27

Attendees: Sofia, Raj.

- Job cost today: about 21 DBU. Within the daily limit.
- One query timed out at 30 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | SKIPPED | 18 | 819,057 | 5.3 |
| revenue_daily | OK | 18 | 3,961,679 | 8.7 |
| dq_checks | RETRY OK | 5 | 4,123,478 | 6.4 |
| priority_list | OK | 36 | 8,845,675 | 2.9 |
| orders_extract | OK | 29 | 2,210,672 | 6.4 |
