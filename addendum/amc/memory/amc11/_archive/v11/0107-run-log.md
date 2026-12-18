# Run log, 2026-06-02

Attendees: Tom, Ken.

- Nightly revenue job ran in 48 minutes. 3567983 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Job cost today: about 14 DBU. Within the daily limit.
- One query timed out at 48 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Tom asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 40 | 4,491,384 | 0.6 |
| priority_list | RETRY OK | 39 | 8,928,027 | 4.4 |
| express_kpis | SKIPPED | 22 | 7,116,181 | 6.1 |
| region_rollup | RETRY OK | 12 | 5,134,754 | 7.7 |
