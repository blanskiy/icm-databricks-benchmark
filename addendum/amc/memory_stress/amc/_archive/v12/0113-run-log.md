# Run log, 2026-06-10

Attendees: Mia, Omar.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 26 DBU. Within the daily limit.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 10 | 1,984,433 | 5.6 |
| revenue_daily | OK | 18 | 3,902,348 | 3.7 |
| priority_list | OK | 13 | 194,174 | 8.4 |
| dashboard_refresh | OK | 32 | 3,463,027 | 8.5 |
| express_kpis | OK | 16 | 716,912 | 1.3 |
