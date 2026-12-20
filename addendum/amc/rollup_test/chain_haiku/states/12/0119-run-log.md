# Run log, 2026-06-18

Attendees: Dana, Tom.

- Job cost today: about 20 DBU. Within the daily limit.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Q from Dana: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 15 | 8,558,968 | 2.3 |
| dashboard_refresh | RETRY OK | 16 | 3,218,593 | 4.3 |
| region_rollup | OK | 26 | 8,970,084 | 5.8 |
| priority_list | SKIPPED | 10 | 692,535 | 3.0 |
| customer_sync | OK | 19 | 2,852,680 | 2.9 |
| revenue_daily | RETRY OK | 4 | 1,508,171 | 1.7 |
| orders_extract | RETRY OK | 7 | 8,855,796 | 6.7 |
