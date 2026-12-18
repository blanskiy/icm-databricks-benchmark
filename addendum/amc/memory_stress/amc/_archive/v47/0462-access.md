# Access requests, 2027-10-12

Attendees: Priya, Sofia.

- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | RETRY OK | 30 | 5,088,256 | 2.2 |
| priority_list | SKIPPED | 28 | 5,910,971 | 3.5 |
| returns_check | OK | 21 | 1,255,956 | 7.6 |
| dq_checks | OK | 1 | 8,634,265 | 4.9 |
| dashboard_refresh | OK | 15 | 4,957,785 | 9.2 |
