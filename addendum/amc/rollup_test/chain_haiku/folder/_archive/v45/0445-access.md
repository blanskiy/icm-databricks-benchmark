# Access requests, 2027-09-17

Attendees: Raj, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Raj asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 6 | 4,004,902 | 2.5 |
| late_lines_report | OK | 28 | 1,470,115 | 4.4 |
| express_kpis | OK | 26 | 8,046,989 | 7.0 |
| priority_list | SKIPPED | 20 | 4,375,021 | 8.6 |
| customer_sync | SKIPPED | 12 | 4,276,723 | 4.2 |
| dq_checks | SKIPPED | 38 | 3,970,012 | 0.2 |
| revenue_daily | OK | 27 | 2,695,027 | 7.1 |
