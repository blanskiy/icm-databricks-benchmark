# Run log, 2026-01-08

Attendees: Ken, Sofia.

- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 22 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 3 DBU. Within the daily limit.
- Ken asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 19 | 2,088,303 | 5.3 |
| express_kpis | RETRY OK | 15 | 7,381,362 | 4.8 |
| late_lines_report | SKIPPED | 38 | 6,591,195 | 6.9 |
| region_rollup | RETRY OK | 26 | 6,661,968 | 5.4 |
