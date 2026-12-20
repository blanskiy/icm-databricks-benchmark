# Access requests, 2026-10-19

Attendees: Dana, Tom.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 39 | 6,204,982 | 8.1 |
| dq_checks | OK | 11 | 3,600,409 | 6.3 |
| priority_list | SKIPPED | 19 | 7,891,514 | 6.4 |
| region_rollup | OK | 18 | 5,478,072 | 5.0 |
| orders_extract | OK | 38 | 5,235,513 | 1.9 |
