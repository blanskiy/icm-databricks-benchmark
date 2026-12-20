# Access requests, 2026-07-16

Attendees: Lee, Tom.

- Audit log review done. No unusual access this week.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Q from Lee: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 3 | 7,217,063 | 6.8 |
| customer_sync | RETRY OK | 14 | 3,313,226 | 6.1 |
| express_kpis | OK | 16 | 6,173,510 | 4.0 |
| orders_extract | OK | 40 | 4,720,251 | 3.0 |
