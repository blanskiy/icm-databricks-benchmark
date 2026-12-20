# Run log, 2026-10-15

Attendees: Omar, Sofia.

- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The warehouse auto-stopped after 7 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 7 minutes. It was a test query, not a scheduled job.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 10 | 4,116,195 | 6.6 |
| orders_extract | OK | 21 | 2,756,880 | 1.0 |
| customer_sync | OK | 2 | 8,142,252 | 7.5 |
| late_lines_report | SKIPPED | 17 | 6,030,359 | 1.2 |
| dq_checks | OK | 7 | 5,991,313 | 6.0 |
| dashboard_refresh | RETRY OK | 20 | 6,871,270 | 5.6 |
| returns_check | OK | 6 | 220,874 | 3.7 |
