# Run log, 2026-07-29

Attendees: Dana, Tom.

- One query timed out at 40 minutes. It was a test query, not a scheduled job.
- Nightly revenue job ran in 40 minutes. 3521631 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Job cost today: about 3 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 20 | 3,685,189 | 9.5 |
| customer_sync | OK | 7 | 5,006,804 | 6.7 |
| dq_checks | OK | 11 | 2,631,808 | 6.6 |
| express_kpis | OK | 7 | 6,856,157 | 4.5 |
| returns_check | SKIPPED | 26 | 1,396,767 | 4.1 |
| revenue_daily | OK | 29 | 7,257,798 | 4.1 |
