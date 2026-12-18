# Run log, 2026-03-05

Attendees: Priya, Tom.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 11 minutes. 2238371 rows written. No errors.
- The warehouse auto-stopped after 11 minutes idle, as configured.
- Job cost today: about 6 DBU. Within the daily limit.
- One query timed out at 11 minutes. It was a test query, not a scheduled job.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 6 | 1,204,497 | 6.1 |
| dq_checks | OK | 11 | 1,662,489 | 7.0 |
| dashboard_refresh | RETRY OK | 40 | 4,025,367 | 8.7 |
| late_lines_report | OK | 3 | 6,008,785 | 0.9 |
| returns_check | OK | 13 | 2,818,374 | 4.5 |
| customer_sync | OK | 18 | 8,165,978 | 9.4 |
| revenue_daily | RETRY OK | 10 | 3,692,433 | 7.2 |
