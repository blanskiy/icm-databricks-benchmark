# Run log, 2027-10-13

Attendees: Raj, Tom.

- Row counts match the source for lineitem, orders and customer.
- One query timed out at 24 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 21 | 3,899,434 | 3.4 |
| revenue_daily | RETRY OK | 37 | 4,497,660 | 5.3 |
| late_lines_report | OK | 40 | 3,148,900 | 7.0 |
| returns_check | SKIPPED | 8 | 4,259,069 | 4.1 |
| orders_extract | SKIPPED | 13 | 3,086,344 | 0.4 |
| customer_sync | RETRY OK | 30 | 6,804,474 | 6.5 |
| priority_list | OK | 7 | 6,636,238 | 6.7 |
