# Access requests, 2027-06-21

Attendees: Sofia, Ken.

- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Ken asked for write access to the gold schema. Denied: read-only for analysts.
- Backlog grooming done. 6 items closed, 1 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 38 | 8,662,572 | 6.7 |
| dashboard_refresh | SKIPPED | 3 | 1,440,333 | 5.9 |
| late_lines_report | OK | 16 | 4,552 | 3.0 |
| orders_extract | SKIPPED | 40 | 682,201 | 0.5 |
| region_rollup | OK | 32 | 747,645 | 3.4 |
| dq_checks | OK | 18 | 4,050,346 | 8.6 |
| revenue_daily | RETRY OK | 40 | 7,170,927 | 8.0 |
