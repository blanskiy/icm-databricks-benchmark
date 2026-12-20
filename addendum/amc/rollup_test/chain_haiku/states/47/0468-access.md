# Access requests, 2027-10-20

Attendees: Ana, Priya.

- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 15 | 4,749,626 | 3.1 |
| express_kpis | OK | 5 | 5,320,633 | 7.6 |
| revenue_daily | OK | 39 | 5,605,129 | 5.3 |
| priority_list | OK | 23 | 6,157,323 | 1.6 |
| orders_extract | SKIPPED | 13 | 1,389,476 | 4.4 |
