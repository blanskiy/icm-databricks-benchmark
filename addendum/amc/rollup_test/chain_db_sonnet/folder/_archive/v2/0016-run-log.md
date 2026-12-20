# Run log, 2026-01-26

Attendees: Ken, Lee.

- One query timed out at 19 minutes. It was a test query, not a scheduled job.
- Nightly revenue job ran in 19 minutes. 3775803 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 10 DBU. Within the daily limit.
- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 16 | 6,552,571 | 4.9 |
| orders_extract | SKIPPED | 23 | 6,358,945 | 5.2 |
| returns_check | SKIPPED | 29 | 5,401,499 | 1.3 |
| dq_checks | OK | 7 | 101,718 | 7.2 |
| customer_sync | SKIPPED | 32 | 3,098,410 | 0.7 |
| region_rollup | OK | 12 | 8,687,339 | 5.6 |
