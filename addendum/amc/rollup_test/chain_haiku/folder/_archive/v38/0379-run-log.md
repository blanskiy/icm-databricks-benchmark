# Run log, 2027-06-17

Attendees: Tom, Sofia.

- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 7 DBU. Within the daily limit.
- One query timed out at 35 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Idea: add a data dictionary page. Tom will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 13 | 6,824,187 | 7.0 |
| orders_extract | SKIPPED | 16 | 3,228,197 | 3.9 |
| late_lines_report | OK | 2 | 6,927,777 | 7.4 |
| revenue_daily | RETRY OK | 35 | 8,134,351 | 4.8 |
| priority_list | SKIPPED | 13 | 5,380,414 | 6.5 |
| returns_check | OK | 16 | 8,775,413 | 2.0 |
