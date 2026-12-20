# Run log, 2026-09-14

Attendees: Sofia, Ken.

- Nightly revenue job ran in 46 minutes. 5441012 rows written. No errors.
- The warehouse auto-stopped after 46 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 46 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- Ken asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 14 | 5,540,290 | 8.7 |
| dq_checks | OK | 40 | 4,906,505 | 9.3 |
| region_rollup | OK | 26 | 7,243,768 | 6.4 |
| customer_sync | OK | 31 | 2,272,190 | 2.5 |
| priority_list | SKIPPED | 6 | 5,996,558 | 0.8 |
