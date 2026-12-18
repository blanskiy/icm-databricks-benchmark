# Access requests, 2028-02-16

Attendees: Sofia, Ana.

- Service principal for the dashboard was rotated. Old secret disabled.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 19 | 6,152,398 | 7.4 |
| returns_check | OK | 28 | 2,023,081 | 4.1 |
| priority_list | OK | 28 | 1,190,287 | 0.3 |
| customer_sync | OK | 3 | 4,781,618 | 4.4 |
| express_kpis | OK | 9 | 4,666,869 | 4.9 |
| dq_checks | RETRY OK | 15 | 3,124,220 | 0.7 |
| late_lines_report | SKIPPED | 13 | 1,275,929 | 3.2 |
