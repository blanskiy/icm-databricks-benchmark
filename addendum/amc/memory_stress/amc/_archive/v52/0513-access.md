# Access requests, 2027-12-22

Attendees: Priya, Ana.

- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Backlog grooming done. 6 items closed, 6 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 8 | 7,282,836 | 4.7 |
| region_rollup | OK | 4 | 4,588,424 | 4.0 |
| express_kpis | SKIPPED | 21 | 7,302,274 | 4.4 |
| customer_sync | OK | 37 | 4,134,396 | 3.0 |
| revenue_daily | OK | 20 | 1,342,696 | 6.5 |
