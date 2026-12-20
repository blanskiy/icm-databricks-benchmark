# Run log, 2027-11-10

Attendees: Omar, Sofia.

- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 25 minutes. 5804883 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 3 DBU. Within the daily limit.
- One query timed out at 25 minutes. It was a test query, not a scheduled job.
- Sofia will pair with Omar on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 5 | 369,892 | 0.5 |
| customer_sync | OK | 38 | 956,869 | 5.9 |
| late_lines_report | OK | 3 | 2,735,128 | 4.1 |
| returns_check | SKIPPED | 23 | 7,769,081 | 3.7 |
