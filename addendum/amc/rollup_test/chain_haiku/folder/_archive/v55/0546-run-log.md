# Run log, 2028-02-07

Attendees: Omar, Mia.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 40 minutes. 1797024 rows written. No errors.
- One query timed out at 40 minutes. It was a test query, not a scheduled job.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 35 | 3,327,957 | 7.3 |
| revenue_daily | SKIPPED | 27 | 7,397,751 | 5.6 |
| customer_sync | OK | 40 | 8,575,811 | 9.0 |
| dashboard_refresh | RETRY OK | 10 | 531,331 | 2.4 |
| returns_check | OK | 9 | 5,049,242 | 4.6 |
| express_kpis | RETRY OK | 23 | 3,537,694 | 0.7 |
| orders_extract | SKIPPED | 24 | 206,079 | 5.6 |
