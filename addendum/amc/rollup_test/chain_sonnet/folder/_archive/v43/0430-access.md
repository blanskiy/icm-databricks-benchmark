# Access requests, 2027-08-27

Attendees: Ken, Tom.

- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- The warehouse auto-stopped after 16 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 13 | 8,200,036 | 7.9 |
| returns_check | OK | 15 | 5,990,891 | 1.0 |
| dq_checks | OK | 19 | 2,814,711 | 7.3 |
| revenue_daily | OK | 6 | 6,710,562 | 6.6 |
| express_kpis | OK | 1 | 8,561,890 | 7.4 |
| customer_sync | SKIPPED | 8 | 3,044,990 | 1.7 |
