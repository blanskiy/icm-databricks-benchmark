# Planning, 2027-09-16

Attendees: Omar, Sofia.

- Idea: add a data dictionary page. Omar will draft it.
- We may move the nightly job to 2 AM. To be discussed.
- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 6 items closed, 2 new.
- We will review the alerting thresholds next month.
- The warehouse auto-stopped after 9 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 40 | 8,803,640 | 6.2 |
| region_rollup | OK | 16 | 180,160 | 3.2 |
| orders_extract | OK | 38 | 2,257,141 | 8.0 |
| customer_sync | OK | 7 | 8,436,614 | 4.0 |
| returns_check | OK | 20 | 3,646,604 | 3.1 |
| dashboard_refresh | RETRY OK | 11 | 8,819,969 | 6.0 |
| express_kpis | OK | 34 | 7,976,097 | 7.3 |
