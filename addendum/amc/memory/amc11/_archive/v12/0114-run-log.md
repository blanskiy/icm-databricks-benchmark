# Run log, 2026-06-11

Attendees: Dana, Lee.

- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 40 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 40 minutes idle, as configured.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 30 | 5,565,423 | 3.7 |
| orders_extract | OK | 24 | 8,107,735 | 3.2 |
| revenue_daily | OK | 40 | 2,924,649 | 2.4 |
| dashboard_refresh | SKIPPED | 29 | 403,613 | 7.3 |
| dq_checks | OK | 4 | 7,623,240 | 5.2 |
