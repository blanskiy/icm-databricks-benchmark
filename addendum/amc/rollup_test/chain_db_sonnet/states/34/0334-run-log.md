# Run log, 2027-04-15

Attendees: Lee, Mia.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 47 minutes. 4607897 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 47 minutes. It was a test query, not a scheduled job.
- Backlog grooming done. 6 items closed, 5 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 14 | 4,890,830 | 6.9 |
| returns_check | OK | 30 | 6,667,364 | 8.5 |
| orders_extract | OK | 17 | 4,211,526 | 4.0 |
| dashboard_refresh | OK | 38 | 2,340,409 | 6.2 |
| late_lines_report | OK | 18 | 2,218,484 | 8.0 |
| priority_list | SKIPPED | 33 | 7,932,243 | 1.8 |
| region_rollup | RETRY OK | 8 | 8,410,337 | 9.4 |
