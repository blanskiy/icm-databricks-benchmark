# Access requests, 2026-01-14

Attendees: Ken, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 40 | 3,169,376 | 2.2 |
| priority_list | OK | 32 | 7,044,629 | 2.1 |
| orders_extract | OK | 37 | 4,470,267 | 8.4 |
| customer_sync | OK | 29 | 8,387,328 | 4.3 |
| express_kpis | SKIPPED | 4 | 392,534 | 6.7 |
| late_lines_report | OK | 29 | 3,125,637 | 2.9 |
