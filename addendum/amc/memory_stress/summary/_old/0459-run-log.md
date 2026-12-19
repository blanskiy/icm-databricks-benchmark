# Run log, 2027-10-07

Attendees: Ken, Priya.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 37 | 8,571,649 | 5.7 |
| returns_check | RETRY OK | 30 | 2,906,370 | 1.6 |
| express_kpis | OK | 19 | 5,947,322 | 2.6 |
| priority_list | OK | 5 | 8,779,784 | 9.4 |
| late_lines_report | SKIPPED | 22 | 4,292,046 | 2.6 |
| dq_checks | RETRY OK | 35 | 6,984,035 | 8.3 |
| orders_extract | OK | 5 | 3,357,249 | 0.3 |
