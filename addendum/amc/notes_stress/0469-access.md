# Access requests, 2027-10-21

Attendees: Ken, Sofia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Job cost today: about 2 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | RETRY OK | 23 | 6,984,805 | 4.9 |
| dq_checks | OK | 35 | 7,719,705 | 5.4 |
| region_rollup | OK | 14 | 7,953,578 | 5.4 |
| dashboard_refresh | OK | 14 | 342,741 | 2.7 |
| priority_list | OK | 35 | 2,153,244 | 4.1 |
