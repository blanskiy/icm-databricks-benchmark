# Access requests, 2026-11-12

Attendees: Ana, Mia.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 9 | 8,618,676 | 8.7 |
| orders_extract | OK | 3 | 2,206,069 | 0.9 |
| returns_check | SKIPPED | 14 | 495,750 | 7.8 |
| customer_sync | OK | 1 | 7,689,082 | 6.6 |
| region_rollup | SKIPPED | 34 | 3,558,978 | 4.5 |
