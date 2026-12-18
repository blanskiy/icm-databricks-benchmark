# Run log, 2027-07-20

Attendees: Omar, Lee.

- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 27 minutes idle, as configured.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 5 | 7,604,818 | 3.9 |
| revenue_daily | RETRY OK | 9 | 3,961,501 | 3.2 |
| orders_extract | OK | 28 | 3,651,656 | 0.5 |
| customer_sync | RETRY OK | 8 | 1,144,339 | 4.9 |
| express_kpis | OK | 1 | 11,989 | 3.9 |
| dashboard_refresh | OK | 19 | 4,567,339 | 8.4 |
