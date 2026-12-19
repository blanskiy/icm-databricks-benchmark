# Run log, 2026-08-12

Attendees: Priya, Sofia.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 7 DBU. Within the daily limit.
- Nightly revenue job ran in 47 minutes. 1699446 rows written. No errors.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 3 | 1,898,583 | 1.1 |
| priority_list | OK | 33 | 1,114,993 | 7.8 |
| dashboard_refresh | RETRY OK | 37 | 8,316,017 | 4.3 |
| returns_check | OK | 22 | 665,539 | 4.3 |
| dq_checks | OK | 6 | 2,145,911 | 4.5 |
| express_kpis | RETRY OK | 28 | 6,647,962 | 6.1 |
