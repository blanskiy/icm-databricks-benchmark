# Access requests, 2026-04-03

Attendees: Lee, Priya.

- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Backlog grooming done. 3 items closed, 1 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 26 | 2,125,549 | 2.1 |
| returns_check | OK | 24 | 308,907 | 6.0 |
| express_kpis | OK | 4 | 1,222,843 | 0.3 |
| customer_sync | OK | 16 | 7,325,582 | 4.4 |
| priority_list | SKIPPED | 6 | 4,497,525 | 5.1 |
| late_lines_report | RETRY OK | 9 | 8,459,699 | 0.4 |
| revenue_daily | OK | 34 | 5,659,854 | 4.3 |
