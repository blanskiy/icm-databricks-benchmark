# Access requests, 2027-03-29

Attendees: Tom, Omar.

- Audit log review done. No unusual access this week.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Job cost today: about 3 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 38 | 6,511,961 | 7.9 |
| priority_list | SKIPPED | 34 | 5,727,168 | 9.4 |
| dq_checks | OK | 1 | 4,451,837 | 9.0 |
| region_rollup | OK | 28 | 6,939,034 | 4.2 |
| customer_sync | OK | 19 | 1,374,772 | 5.2 |
| revenue_daily | OK | 15 | 3,013,267 | 9.1 |
