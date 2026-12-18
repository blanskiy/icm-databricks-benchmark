# Access requests, 2026-10-27

Attendees: Ken, Dana.

- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Job cost today: about 25 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 36 | 3,964,580 | 6.6 |
| dq_checks | OK | 4 | 3,445,131 | 0.3 |
| returns_check | OK | 11 | 1,713,378 | 2.7 |
| customer_sync | OK | 36 | 508,417 | 5.6 |
