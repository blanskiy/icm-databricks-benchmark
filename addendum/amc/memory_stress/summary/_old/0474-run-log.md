# Run log, 2027-10-28

Attendees: Sofia, Priya.

- Nightly revenue job ran in 17 minutes. 5426127 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 17 minutes. It was a test query, not a scheduled job.
- Job cost today: about 5 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 31 | 8,727,975 | 2.8 |
| express_kpis | OK | 19 | 521,322 | 1.9 |
| dq_checks | OK | 38 | 4,554,040 | 3.7 |
| region_rollup | OK | 40 | 4,297,431 | 4.4 |
| revenue_daily | OK | 16 | 4,381,559 | 5.1 |
| orders_extract | RETRY OK | 30 | 8,997,917 | 3.7 |
