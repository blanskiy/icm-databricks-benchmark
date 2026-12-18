# Run log, 2026-05-18

Attendees: Omar, Dana.

- Job cost today: about 24 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 42 minutes. It was a test query, not a scheduled job.
- Dana will pair with Omar on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 39 | 3,921,460 | 2.7 |
| dq_checks | OK | 14 | 1,881,526 | 5.7 |
| customer_sync | OK | 39 | 3,324,265 | 6.8 |
| dashboard_refresh | OK | 39 | 4,427,186 | 8.4 |
| revenue_daily | OK | 4 | 6,299,330 | 0.5 |
| returns_check | SKIPPED | 1 | 3,120,299 | 7.1 |
