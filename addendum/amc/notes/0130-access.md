# Access requests, 2026-07-03

Attendees: Omar, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 17 | 4,124,909 | 4.1 |
| returns_check | OK | 40 | 8,076,268 | 6.5 |
| revenue_daily | OK | 40 | 3,213,109 | 3.4 |
| dq_checks | RETRY OK | 18 | 8,268,412 | 3.8 |
| region_rollup | OK | 22 | 3,176,348 | 7.5 |
| orders_extract | OK | 8 | 6,297,655 | 8.5 |
| express_kpis | RETRY OK | 1 | 7,093,214 | 2.8 |
