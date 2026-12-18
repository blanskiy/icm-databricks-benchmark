# Run log, 2026-09-17

Attendees: Sofia, Omar.

- Job cost today: about 2 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 26 minutes. 2458697 rows written. No errors.
- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | SKIPPED | 36 | 1,967,262 | 7.6 |
| dq_checks | RETRY OK | 22 | 4,214,684 | 1.1 |
| customer_sync | OK | 12 | 5,422,945 | 7.9 |
| express_kpis | OK | 7 | 5,941,621 | 5.3 |
| dashboard_refresh | OK | 17 | 3,366,839 | 7.0 |
| orders_extract | OK | 12 | 5,710,426 | 8.6 |
| revenue_daily | OK | 24 | 7,089,459 | 3.2 |
