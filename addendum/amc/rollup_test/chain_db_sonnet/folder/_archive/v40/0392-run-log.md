# Run log, 2027-07-06

Attendees: Dana, Ken.

- One query timed out at 48 minutes. It was a test query, not a scheduled job.
- Nightly revenue job ran in 48 minutes. 5088713 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 21 | 7,313,122 | 6.2 |
| express_kpis | OK | 40 | 694,377 | 3.9 |
| returns_check | SKIPPED | 28 | 3,025,693 | 3.2 |
| dashboard_refresh | RETRY OK | 22 | 7,855,713 | 5.0 |
| revenue_daily | OK | 9 | 8,489,145 | 7.4 |
| priority_list | OK | 12 | 4,240,278 | 3.5 |
