# Access requests, 2026-12-23

Attendees: Dana, Ken.

- Ken asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Ken will pair with Dana on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 39 | 2,932,228 | 0.4 |
| late_lines_report | OK | 15 | 2,236,908 | 7.2 |
| customer_sync | OK | 37 | 4,649,338 | 6.1 |
| express_kpis | SKIPPED | 10 | 6,071,159 | 1.9 |
| region_rollup | SKIPPED | 33 | 1,793,101 | 6.4 |
| returns_check | OK | 12 | 6,716,593 | 8.8 |
