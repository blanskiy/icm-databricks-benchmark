# Run log, 2026-01-15

Attendees: Lee, Ken.

- One query timed out at 14 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 14 minutes idle, as configured.
- Job cost today: about 15 DBU. Within the daily limit.
- Nightly revenue job ran in 14 minutes. 1130654 rows written. No errors.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 20 | 3,094,020 | 0.4 |
| priority_list | OK | 39 | 1,888,818 | 4.0 |
| orders_extract | SKIPPED | 2 | 8,737,609 | 1.7 |
| express_kpis | RETRY OK | 16 | 3,869,744 | 5.8 |
| revenue_daily | RETRY OK | 23 | 4,087,950 | 6.2 |
| dashboard_refresh | OK | 5 | 8,030,738 | 1.7 |
| region_rollup | OK | 40 | 7,947,776 | 9.5 |
