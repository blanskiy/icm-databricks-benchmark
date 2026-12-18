# Access requests, 2026-06-08

Attendees: Dana, Tom.

- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 32 | 4,030,298 | 0.5 |
| revenue_daily | OK | 24 | 5,505,561 | 0.7 |
| dq_checks | OK | 1 | 5,050,804 | 3.0 |
| customer_sync | RETRY OK | 8 | 8,568,338 | 8.8 |
| priority_list | OK | 25 | 5,476,896 | 1.3 |
