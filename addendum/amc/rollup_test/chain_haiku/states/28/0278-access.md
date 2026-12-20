# Access requests, 2027-01-27

Attendees: Priya, Ana.

- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 2 | 5,217,713 | 6.9 |
| revenue_daily | RETRY OK | 40 | 3,780,073 | 0.9 |
| late_lines_report | OK | 32 | 6,342,634 | 5.1 |
| customer_sync | SKIPPED | 31 | 5,462,955 | 4.5 |
| orders_extract | RETRY OK | 11 | 7,377,050 | 1.2 |
