# Run log, 2026-02-11

Attendees: Lee, Mia.

- The warehouse auto-stopped after 32 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 32 minutes. 3296997 rows written. No errors.
- One query timed out at 32 minutes. It was a test query, not a scheduled job.
- Lee is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 1 | 7,629,439 | 9.2 |
| dq_checks | RETRY OK | 3 | 4,104,797 | 3.8 |
| dashboard_refresh | SKIPPED | 23 | 1,537,241 | 0.3 |
| late_lines_report | OK | 7 | 3,046,919 | 8.0 |
