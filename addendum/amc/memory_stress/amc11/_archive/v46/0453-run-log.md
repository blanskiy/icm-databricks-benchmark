# Run log, 2027-09-29

Attendees: Sofia, Omar.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 21 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 21 minutes idle, as configured.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 7 | 3,921,142 | 3.2 |
| returns_check | OK | 22 | 7,892,766 | 5.6 |
| region_rollup | SKIPPED | 19 | 731,759 | 8.8 |
| priority_list | RETRY OK | 5 | 8,450,396 | 2.4 |
| late_lines_report | OK | 15 | 8,241,498 | 0.4 |
| express_kpis | SKIPPED | 9 | 5,097,426 | 8.0 |
| orders_extract | RETRY OK | 3 | 5,156,837 | 2.0 |
