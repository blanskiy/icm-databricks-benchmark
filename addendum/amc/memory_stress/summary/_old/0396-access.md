# Access requests, 2027-07-12

Attendees: Omar, Mia.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Mia will pair with Omar on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 38 | 3,050,901 | 4.1 |
| express_kpis | OK | 17 | 3,661,751 | 1.9 |
| priority_list | OK | 34 | 4,978,850 | 2.9 |
| revenue_daily | SKIPPED | 39 | 266,477 | 5.0 |
