# Access requests, 2028-02-24

Attendees: Sofia, Ana.

- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 25 | 6,787,135 | 2.3 |
| express_kpis | OK | 29 | 5,403,939 | 0.9 |
| revenue_daily | SKIPPED | 18 | 8,457,617 | 8.5 |
| orders_extract | SKIPPED | 8 | 3,770,275 | 6.4 |
| late_lines_report | OK | 24 | 4,757,016 | 3.6 |
| priority_list | RETRY OK | 17 | 7,764,903 | 7.0 |
| region_rollup | OK | 33 | 3,316,676 | 7.9 |
