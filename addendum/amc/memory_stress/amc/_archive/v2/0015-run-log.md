# Run log, 2026-01-23

Attendees: Mia, Priya.

- Job cost today: about 3 DBU. Within the daily limit.
- Nightly revenue job ran in 41 minutes. 4362616 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 1 | 6,894,812 | 2.0 |
| returns_check | OK | 17 | 4,357,026 | 9.4 |
| customer_sync | OK | 6 | 7,829,223 | 7.8 |
| priority_list | SKIPPED | 10 | 5,360,446 | 7.1 |
