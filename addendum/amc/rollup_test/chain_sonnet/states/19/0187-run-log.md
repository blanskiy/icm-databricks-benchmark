# Run log, 2026-09-22

Attendees: Ana, Raj.

- The warehouse auto-stopped after 28 minutes idle, as configured.
- Job cost today: about 8 DBU. Within the daily limit.
- One query timed out at 28 minutes. It was a test query, not a scheduled job.
- Nightly revenue job ran in 28 minutes. 523475 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 3 | 5,544,458 | 9.1 |
| revenue_daily | OK | 35 | 1,566,278 | 1.4 |
| region_rollup | SKIPPED | 34 | 1,906,853 | 5.1 |
| returns_check | RETRY OK | 21 | 7,934,460 | 6.2 |
| express_kpis | OK | 5 | 1,867,128 | 9.4 |
| dq_checks | OK | 19 | 1,023,094 | 2.1 |
| priority_list | RETRY OK | 16 | 2,241,183 | 4.3 |
