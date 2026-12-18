# Run log, 2026-10-02

Attendees: Tom, Sofia.

- Job cost today: about 19 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- The warehouse auto-stopped after 6 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Tom asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 2 | 8,781,224 | 1.6 |
| priority_list | OK | 25 | 4,411,222 | 0.8 |
| late_lines_report | OK | 22 | 3,154,757 | 4.6 |
| express_kpis | OK | 11 | 4,867,585 | 7.4 |
