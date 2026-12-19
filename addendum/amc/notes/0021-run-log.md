# Run log, 2026-02-02

Attendees: Ken, Priya.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Ken asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 7 | 5,528,348 | 0.4 |
| orders_extract | OK | 20 | 6,927,596 | 5.1 |
| returns_check | OK | 13 | 1,729,696 | 5.6 |
| dashboard_refresh | OK | 33 | 7,021,031 | 7.9 |
| region_rollup | RETRY OK | 2 | 7,663,943 | 0.9 |
| customer_sync | RETRY OK | 12 | 4,631,240 | 2.6 |
| dq_checks | OK | 30 | 5,915,660 | 8.4 |
