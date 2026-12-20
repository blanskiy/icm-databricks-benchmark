# Access requests, 2026-11-05

Attendees: Lee, Ken.

- Ken asked for write access to the gold schema. Denied: read-only for analysts.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 19 | 6,996,566 | 0.7 |
| revenue_daily | OK | 24 | 7,207,841 | 0.6 |
| dq_checks | SKIPPED | 13 | 1,759,779 | 3.7 |
| express_kpis | SKIPPED | 36 | 5,451,357 | 3.9 |
| customer_sync | OK | 28 | 4,381,815 | 6.5 |
| dashboard_refresh | OK | 20 | 5,655,275 | 8.2 |
| priority_list | OK | 35 | 3,406,808 | 1.7 |
