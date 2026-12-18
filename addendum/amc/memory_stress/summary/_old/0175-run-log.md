# Run log, 2026-09-04

Attendees: Priya, Ken.

- One query timed out at 43 minutes. It was a test query, not a scheduled job.
- Job cost today: about 20 DBU. Within the daily limit.
- Nightly revenue job ran in 43 minutes. 3378019 rows written. No errors.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 17 | 5,051,226 | 1.9 |
| priority_list | OK | 37 | 458,416 | 2.1 |
| dq_checks | OK | 36 | 1,299,340 | 5.8 |
| customer_sync | OK | 22 | 5,274,974 | 0.9 |
| express_kpis | RETRY OK | 27 | 6,307,836 | 1.3 |
| orders_extract | SKIPPED | 28 | 448,743 | 7.3 |
