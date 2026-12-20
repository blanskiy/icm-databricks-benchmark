# Run log, 2027-09-28

Attendees: Mia, Sofia.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 11 minutes. 731948 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 24 | 895,468 | 5.0 |
| express_kpis | OK | 18 | 8,110,257 | 8.9 |
| region_rollup | OK | 35 | 4,522,682 | 7.8 |
| priority_list | OK | 14 | 5,868,161 | 5.7 |
| dq_checks | OK | 4 | 8,130,500 | 8.4 |
| returns_check | OK | 22 | 6,719,719 | 1.2 |
