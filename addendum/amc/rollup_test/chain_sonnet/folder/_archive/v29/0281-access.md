# Access requests, 2027-02-01

Attendees: Sofia, Dana.

- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 7 | 6,237,169 | 2.0 |
| orders_extract | OK | 21 | 1,075,400 | 4.9 |
| region_rollup | SKIPPED | 6 | 5,979,058 | 6.4 |
| returns_check | SKIPPED | 31 | 6,132,834 | 8.3 |
