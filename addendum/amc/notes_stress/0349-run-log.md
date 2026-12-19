# Run log, 2027-05-06

Attendees: Sofia, Lee.

- The warehouse auto-stopped after 10 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 10 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 25 | 4,659,761 | 8.4 |
| region_rollup | SKIPPED | 8 | 5,814,082 | 0.7 |
| priority_list | OK | 18 | 7,367,779 | 4.9 |
| late_lines_report | SKIPPED | 28 | 5,848,970 | 8.0 |
| express_kpis | OK | 40 | 5,677,070 | 9.2 |
| customer_sync | SKIPPED | 34 | 5,033,097 | 2.2 |
