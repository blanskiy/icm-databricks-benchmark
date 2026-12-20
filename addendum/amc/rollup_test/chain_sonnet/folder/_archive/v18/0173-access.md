# Access requests, 2026-09-02

Attendees: Lee, Mia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 6 | 5,271,402 | 6.5 |
| dashboard_refresh | OK | 14 | 663,477 | 4.4 |
| region_rollup | SKIPPED | 19 | 7,505,362 | 8.7 |
| customer_sync | OK | 31 | 1,971,204 | 7.2 |
| orders_extract | RETRY OK | 21 | 525,299 | 5.2 |
| returns_check | OK | 10 | 7,506,059 | 1.3 |
