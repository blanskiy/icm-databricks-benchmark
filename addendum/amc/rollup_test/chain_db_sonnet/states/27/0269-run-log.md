# Run log, 2027-01-14

Attendees: Sofia, Dana.

- One query timed out at 25 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 25 minutes idle, as configured.
- Nightly revenue job ran in 25 minutes. 2152422 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Backlog grooming done. 4 items closed, 3 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 6 | 1,193,724 | 2.2 |
| late_lines_report | OK | 2 | 8,054,297 | 2.5 |
| revenue_daily | SKIPPED | 13 | 3,518,589 | 9.2 |
| customer_sync | OK | 24 | 510,176 | 3.4 |
| priority_list | OK | 1 | 1,783,241 | 2.5 |
