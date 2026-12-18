# Run log, 2027-02-04

Attendees: Lee, Mia.

- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 9 minutes. It was a test query, not a scheduled job.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | RETRY OK | 27 | 326,768 | 1.9 |
| priority_list | SKIPPED | 36 | 734,948 | 6.6 |
| express_kpis | SKIPPED | 8 | 8,718,562 | 9.3 |
| returns_check | OK | 29 | 6,711,463 | 2.9 |
| customer_sync | OK | 23 | 4,275,763 | 8.2 |
| orders_extract | OK | 7 | 2,443,684 | 2.8 |
| late_lines_report | OK | 30 | 445,338 | 1.1 |
