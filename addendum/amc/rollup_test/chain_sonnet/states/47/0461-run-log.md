# Run log, 2027-10-11

Attendees: Ana, Raj.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 18 minutes. It was a test query, not a scheduled job.
- Job cost today: about 15 DBU. Within the daily limit.
- The warehouse auto-stopped after 18 minutes idle, as configured.
- Audit log review done. No unusual access this week.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 20 | 2,075,736 | 6.0 |
| late_lines_report | RETRY OK | 31 | 6,932,249 | 2.9 |
| express_kpis | RETRY OK | 25 | 1,571,889 | 3.8 |
| revenue_daily | OK | 37 | 7,702,210 | 1.6 |
| dq_checks | OK | 13 | 5,253,069 | 0.9 |
| priority_list | SKIPPED | 1 | 322,729 | 5.8 |
