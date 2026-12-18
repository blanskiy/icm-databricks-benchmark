# Run log, 2026-07-01

Attendees: Dana, Ken.

- Nightly revenue job ran in 13 minutes. 2989901 rows written. No errors.
- The warehouse auto-stopped after 13 minutes idle, as configured.
- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 13 minutes. It was a test query, not a scheduled job.
- Ken asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 12 | 2,926,900 | 0.5 |
| customer_sync | RETRY OK | 1 | 7,903,439 | 3.9 |
| express_kpis | SKIPPED | 11 | 6,879,269 | 7.2 |
| region_rollup | RETRY OK | 13 | 5,856,985 | 5.4 |
| late_lines_report | OK | 32 | 3,424,005 | 1.0 |
| returns_check | OK | 21 | 6,125,594 | 5.1 |
| dq_checks | OK | 7 | 7,865,871 | 3.8 |
