# Access requests, 2027-04-23

Attendees: Ken, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 19 | 7,927,680 | 5.7 |
| dashboard_refresh | SKIPPED | 15 | 8,124,211 | 2.5 |
| express_kpis | RETRY OK | 3 | 1,448,216 | 5.8 |
| late_lines_report | OK | 31 | 2,150,102 | 0.6 |
| customer_sync | OK | 11 | 6,764,908 | 7.7 |
