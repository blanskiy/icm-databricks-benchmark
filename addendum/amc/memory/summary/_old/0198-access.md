# Access requests, 2026-10-07

Attendees: Ken, Priya.

- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 12 | 1,433,360 | 2.4 |
| returns_check | RETRY OK | 19 | 7,843,160 | 3.4 |
| dashboard_refresh | RETRY OK | 25 | 1,446,480 | 8.7 |
| revenue_daily | RETRY OK | 20 | 3,833,765 | 1.8 |
| dq_checks | OK | 17 | 3,860,769 | 3.4 |
| customer_sync | OK | 30 | 6,541,900 | 2.4 |
