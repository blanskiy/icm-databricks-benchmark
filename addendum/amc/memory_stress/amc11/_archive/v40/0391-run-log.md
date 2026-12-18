# Run log, 2027-07-05

Attendees: Mia, Omar.

- The warehouse auto-stopped after 41 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 40 | 4,120,173 | 0.5 |
| returns_check | SKIPPED | 21 | 4,439,698 | 8.0 |
| express_kpis | RETRY OK | 23 | 8,641,178 | 4.4 |
| priority_list | OK | 18 | 5,565,884 | 6.8 |
| customer_sync | OK | 5 | 2,079,021 | 4.8 |
| dq_checks | OK | 20 | 6,336,997 | 0.5 |
