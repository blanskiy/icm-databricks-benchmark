# Run log, 2027-02-09

Attendees: Dana, Ana.

- One query timed out at 11 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 2 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 16 | 2,443,108 | 9.1 |
| dashboard_refresh | OK | 33 | 4,298,177 | 2.7 |
| region_rollup | OK | 5 | 3,542,448 | 4.8 |
| dq_checks | OK | 22 | 8,529,684 | 7.3 |
| priority_list | OK | 7 | 6,617,192 | 7.0 |
| customer_sync | SKIPPED | 10 | 1,075,827 | 5.8 |
| returns_check | RETRY OK | 1 | 4,687,219 | 7.8 |
