# Run log, 2026-09-03

Attendees: Dana, Tom.

- Job cost today: about 23 DBU. Within the daily limit.
- One query timed out at 38 minutes. It was a test query, not a scheduled job.
- Nightly revenue job ran in 38 minutes. 5034570 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Dana asked about the new laptop policy. Not our topic; sent to IT.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 2 | 527,875 | 1.8 |
| returns_check | OK | 3 | 2,342,605 | 1.1 |
| priority_list | OK | 38 | 4,758,092 | 3.5 |
| late_lines_report | OK | 29 | 631,862 | 1.2 |
| dashboard_refresh | SKIPPED | 9 | 1,018,700 | 2.9 |
| dq_checks | OK | 3 | 8,933,569 | 1.7 |
