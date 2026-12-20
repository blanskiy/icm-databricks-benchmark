# Run log, 2026-06-25

Attendees: Raj, Ana.

- The warehouse auto-stopped after 22 minutes idle, as configured.
- Job cost today: about 18 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 26 | 3,216,728 | 3.4 |
| orders_extract | OK | 33 | 3,969,197 | 3.7 |
| revenue_daily | SKIPPED | 37 | 7,919,312 | 1.7 |
| region_rollup | OK | 13 | 2,840,428 | 2.1 |
| customer_sync | RETRY OK | 12 | 4,362,693 | 9.0 |
| express_kpis | OK | 27 | 5,372,975 | 4.1 |
| dq_checks | OK | 2 | 6,359,521 | 1.3 |
