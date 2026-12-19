# Access requests, 2027-04-01

Attendees: Ken, Ana.

- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 34 | 5,312,417 | 7.5 |
| orders_extract | SKIPPED | 16 | 243,911 | 2.1 |
| region_rollup | OK | 12 | 3,892,192 | 2.5 |
| returns_check | OK | 2 | 5,927,415 | 1.8 |
| late_lines_report | SKIPPED | 23 | 4,705,664 | 4.9 |
| dashboard_refresh | RETRY OK | 20 | 650,360 | 1.3 |
| priority_list | OK | 32 | 739,728 | 5.5 |
