# Run log, 2027-01-06

Attendees: Ana, Sofia.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 47 minutes. 5253853 rows written. No errors.
- Job cost today: about 3 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 47 minutes. It was a test query, not a scheduled job.
- Backlog grooming done. 6 items closed, 5 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 27 | 1,187,080 | 5.6 |
| orders_extract | OK | 25 | 3,309,280 | 6.0 |
| dashboard_refresh | OK | 8 | 7,544,219 | 4.6 |
| dq_checks | OK | 9 | 3,582,097 | 1.1 |
| express_kpis | OK | 2 | 8,530,530 | 3.7 |
