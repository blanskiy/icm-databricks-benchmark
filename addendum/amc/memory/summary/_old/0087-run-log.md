# Run log, 2026-05-05

Attendees: Dana, Lee.

- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 7 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 7 minutes. It was a test query, not a scheduled job.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 32 | 4,025,541 | 0.6 |
| region_rollup | OK | 39 | 5,870,421 | 3.0 |
| orders_extract | OK | 15 | 7,173,831 | 0.5 |
| express_kpis | RETRY OK | 39 | 7,783,984 | 9.4 |
| dq_checks | OK | 38 | 7,322,471 | 7.7 |
