# Access requests, 2027-01-13

Attendees: Lee, Sofia.

- Audit log review done. No unusual access this week.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 14 | 257,719 | 5.7 |
| orders_extract | OK | 40 | 6,844,582 | 2.8 |
| express_kpis | OK | 35 | 4,636,552 | 6.5 |
| returns_check | OK | 22 | 5,186,954 | 4.6 |
| revenue_daily | SKIPPED | 14 | 5,370,715 | 7.6 |
| dashboard_refresh | OK | 23 | 7,994,513 | 3.1 |
