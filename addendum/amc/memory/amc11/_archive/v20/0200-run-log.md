# Run log, 2026-10-09

Attendees: Dana, Lee.

- Job cost today: about 21 DBU. Within the daily limit.
- The warehouse auto-stopped after 30 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 30 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 11 | 3,206,294 | 9.2 |
| express_kpis | OK | 14 | 5,406,802 | 8.7 |
| revenue_daily | OK | 15 | 1,873,004 | 5.0 |
| dq_checks | RETRY OK | 27 | 6,097,644 | 9.4 |
