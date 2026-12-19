# Access requests, 2027-12-14

Attendees: Mia, Sofia.

- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Sofia will pair with Mia on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 6 | 2,239,638 | 4.7 |
| dashboard_refresh | SKIPPED | 32 | 146,560 | 3.8 |
| orders_extract | SKIPPED | 11 | 8,515,195 | 4.5 |
| late_lines_report | OK | 38 | 1,038,112 | 9.2 |
