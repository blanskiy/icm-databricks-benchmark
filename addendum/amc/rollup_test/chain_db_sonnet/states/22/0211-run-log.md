# Run log, 2026-10-26

Attendees: Sofia, Ken.

- Data quality check passed: no null ship dates, no negative prices.
- Job cost today: about 19 DBU. Within the daily limit.
- The warehouse auto-stopped after 13 minutes idle, as configured.
- One query timed out at 13 minutes. It was a test query, not a scheduled job.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 25 | 6,060,651 | 9.3 |
| late_lines_report | RETRY OK | 26 | 3,432,374 | 2.1 |
| orders_extract | OK | 22 | 6,757,300 | 4.6 |
| region_rollup | RETRY OK | 27 | 5,967,178 | 7.6 |
| dq_checks | OK | 39 | 7,411,136 | 3.5 |
