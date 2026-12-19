# Access requests, 2026-02-23

Attendees: Dana, Mia.

- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 36 | 8,956,472 | 3.2 |
| express_kpis | OK | 22 | 3,625,021 | 1.4 |
| revenue_daily | OK | 9 | 6,619,805 | 5.9 |
| dashboard_refresh | OK | 8 | 6,345,328 | 2.1 |
| priority_list | OK | 14 | 6,198,388 | 9.4 |
| region_rollup | OK | 21 | 1,696,629 | 4.3 |
