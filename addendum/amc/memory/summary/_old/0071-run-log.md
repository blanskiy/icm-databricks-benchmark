# Run log, 2026-04-13

Attendees: Dana, Tom.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 30 DBU. Within the daily limit.
- The warehouse auto-stopped after 28 minutes idle, as configured.
- One query timed out at 28 minutes. It was a test query, not a scheduled job.
- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 35 | 6,907,540 | 2.2 |
| customer_sync | OK | 11 | 4,181,818 | 2.5 |
| revenue_daily | RETRY OK | 9 | 1,648,635 | 2.6 |
| late_lines_report | SKIPPED | 4 | 7,371,579 | 0.4 |
| dq_checks | SKIPPED | 29 | 88,506 | 1.6 |
| dashboard_refresh | SKIPPED | 14 | 528,878 | 6.0 |
