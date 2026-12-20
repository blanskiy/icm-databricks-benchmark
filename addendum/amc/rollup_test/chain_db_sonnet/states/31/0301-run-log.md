# Run log, 2027-03-01

Attendees: Ken, Raj.

- Nightly revenue job ran in 29 minutes. 4222552 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Ken asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 33 | 3,492,990 | 6.2 |
| customer_sync | OK | 38 | 3,459,682 | 0.4 |
| returns_check | SKIPPED | 3 | 449,524 | 3.7 |
| dashboard_refresh | OK | 1 | 7,573,258 | 4.4 |
