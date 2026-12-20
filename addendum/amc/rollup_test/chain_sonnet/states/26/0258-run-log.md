# Run log, 2026-12-30

Attendees: Ana, Raj.

- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 6 minutes. 4531642 rows written. No errors.
- The warehouse auto-stopped after 6 minutes idle, as configured.
- One query timed out at 6 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | RETRY OK | 12 | 3,414,223 | 9.1 |
| orders_extract | RETRY OK | 15 | 4,443,564 | 3.5 |
| customer_sync | OK | 37 | 2,788,466 | 2.6 |
| region_rollup | RETRY OK | 18 | 6,833,693 | 3.1 |
