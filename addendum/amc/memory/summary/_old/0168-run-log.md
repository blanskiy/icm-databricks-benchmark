# Run log, 2026-08-26

Attendees: Dana, Ana.

- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 11 DBU. Within the daily limit.
- Nightly revenue job ran in 48 minutes. 1970795 rows written. No errors.
- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 30 | 2,236,983 | 5.2 |
| revenue_daily | OK | 36 | 4,128,865 | 0.6 |
| dq_checks | SKIPPED | 21 | 2,228,200 | 8.7 |
| region_rollup | SKIPPED | 28 | 5,196,035 | 0.6 |
| express_kpis | OK | 27 | 2,484,464 | 8.0 |
| orders_extract | RETRY OK | 35 | 8,636,495 | 5.5 |
| customer_sync | SKIPPED | 34 | 6,994,938 | 7.3 |
