# Run log, 2026-04-07

Attendees: Sofia, Ana.

- Job cost today: about 27 DBU. Within the daily limit.
- One query timed out at 17 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- The warehouse auto-stopped after 17 minutes idle, as configured.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 38 | 8,015,898 | 0.7 |
| region_rollup | SKIPPED | 24 | 33,475 | 7.0 |
| late_lines_report | OK | 16 | 3,535,219 | 2.3 |
| revenue_daily | OK | 3 | 8,212,203 | 8.6 |
| priority_list | RETRY OK | 8 | 2,530,516 | 8.9 |
| customer_sync | OK | 24 | 7,137,388 | 4.7 |
