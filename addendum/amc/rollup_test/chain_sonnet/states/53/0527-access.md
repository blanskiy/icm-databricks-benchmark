# Access requests, 2028-01-11

Attendees: Sofia, Mia.

- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 40 | 8,974,154 | 5.0 |
| express_kpis | OK | 33 | 6,263,040 | 0.4 |
| orders_extract | RETRY OK | 4 | 5,448,637 | 2.1 |
| dashboard_refresh | OK | 26 | 8,520,607 | 9.4 |
| late_lines_report | OK | 25 | 3,014,815 | 8.0 |
| region_rollup | OK | 27 | 3,155,979 | 5.5 |
| dq_checks | SKIPPED | 19 | 7,401,933 | 3.2 |
