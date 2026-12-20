# Run log, 2026-05-11

Attendees: Tom, Ana.

- Row counts match the source for lineitem, orders and customer.
- One query timed out at 20 minutes. It was a test query, not a scheduled job.
- Job cost today: about 8 DBU. Within the daily limit.
- The warehouse auto-stopped after 20 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 37 | 4,568,042 | 1.8 |
| region_rollup | OK | 26 | 6,122,469 | 6.7 |
| customer_sync | RETRY OK | 27 | 4,276,956 | 8.9 |
| express_kpis | RETRY OK | 19 | 6,975,531 | 4.1 |
