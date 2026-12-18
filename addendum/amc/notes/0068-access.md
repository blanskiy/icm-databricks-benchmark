# Access requests, 2026-04-08

Attendees: Dana, Tom.

- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 15 | 5,381,568 | 0.7 |
| region_rollup | RETRY OK | 28 | 5,536,974 | 7.0 |
| express_kpis | SKIPPED | 8 | 4,995,518 | 6.9 |
| late_lines_report | OK | 23 | 5,820,384 | 1.2 |
| priority_list | OK | 33 | 1,988,937 | 4.6 |
| dashboard_refresh | OK | 27 | 415,505 | 6.6 |
| customer_sync | RETRY OK | 17 | 7,181,222 | 6.9 |
