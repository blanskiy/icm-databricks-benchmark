# Run log, 2026-02-06

Attendees: Priya, Dana.

- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 18 minutes. It was a test query, not a scheduled job.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | SKIPPED | 29 | 3,931,650 | 9.2 |
| orders_extract | RETRY OK | 16 | 646,844 | 5.2 |
| priority_list | OK | 12 | 6,927,710 | 7.5 |
| late_lines_report | RETRY OK | 13 | 7,953,012 | 1.0 |
