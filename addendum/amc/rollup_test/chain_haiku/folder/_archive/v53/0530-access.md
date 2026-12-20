# Access requests, 2028-01-14

Attendees: Priya, Mia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 33 | 5,937,329 | 5.3 |
| priority_list | RETRY OK | 33 | 5,653,662 | 4.7 |
| orders_extract | OK | 34 | 2,446,372 | 5.6 |
| late_lines_report | OK | 31 | 4,425,003 | 4.1 |
