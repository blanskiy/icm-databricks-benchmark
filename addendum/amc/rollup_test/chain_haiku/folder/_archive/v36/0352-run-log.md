# Run log, 2027-05-11

Attendees: Raj, Ken.

- Nightly revenue job ran in 22 minutes. 2135164 rows written. No errors.
- Job cost today: about 25 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The warehouse auto-stopped after 22 minutes idle, as configured.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | RETRY OK | 18 | 7,391,434 | 1.0 |
| revenue_daily | OK | 13 | 1,970,887 | 6.6 |
| customer_sync | OK | 15 | 3,690,814 | 7.1 |
| priority_list | OK | 33 | 8,426,055 | 8.7 |
