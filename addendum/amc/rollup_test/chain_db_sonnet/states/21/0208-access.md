# Access requests, 2026-10-21

Attendees: Sofia, Raj.

- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 38 | 1,365,519 | 3.2 |
| revenue_daily | OK | 40 | 6,704,059 | 8.6 |
| customer_sync | OK | 11 | 3,964,988 | 3.7 |
| returns_check | RETRY OK | 17 | 52,994 | 8.6 |
