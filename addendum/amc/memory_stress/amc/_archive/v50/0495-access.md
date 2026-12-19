# Access requests, 2027-11-26

Attendees: Lee, Raj.

- Audit log review done. No unusual access this week.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- The warehouse auto-stopped after 40 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 11 | 7,025,630 | 1.9 |
| express_kpis | SKIPPED | 30 | 119,652 | 8.5 |
| dq_checks | SKIPPED | 16 | 838,799 | 5.2 |
| returns_check | OK | 26 | 3,583,115 | 3.6 |
| region_rollup | RETRY OK | 34 | 5,298,755 | 6.6 |
| customer_sync | OK | 37 | 1,768,382 | 5.6 |
| dashboard_refresh | OK | 38 | 633,874 | 9.4 |
