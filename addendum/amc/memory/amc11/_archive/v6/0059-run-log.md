# Run log, 2026-03-26

Attendees: Dana, Tom.

- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 15 minutes. It was a test query, not a scheduled job.
- Job cost today: about 12 DBU. Within the daily limit.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Dana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | RETRY OK | 25 | 5,071,350 | 3.6 |
| priority_list | RETRY OK | 13 | 1,268,063 | 2.5 |
| revenue_daily | RETRY OK | 7 | 6,450,349 | 6.4 |
| orders_extract | RETRY OK | 1 | 120,396 | 6.8 |
