# Run log, 2027-07-08

Attendees: Raj, Priya.

- Job cost today: about 23 DBU. Within the daily limit.
- One query timed out at 32 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 32 minutes idle, as configured.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 32 | 777,933 | 8.5 |
| returns_check | OK | 2 | 4,967,376 | 7.9 |
| orders_extract | RETRY OK | 35 | 8,524,520 | 3.1 |
| dq_checks | OK | 15 | 7,942,497 | 4.5 |
| customer_sync | OK | 5 | 8,730,661 | 1.2 |
