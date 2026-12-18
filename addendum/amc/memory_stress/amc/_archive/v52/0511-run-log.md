# Run log, 2027-12-20

Attendees: Ken, Raj.

- Job cost today: about 29 DBU. Within the daily limit.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 35 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- Audit log review done. No unusual access this week.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 1 | 265,195 | 8.2 |
| customer_sync | OK | 32 | 8,376,844 | 8.1 |
| returns_check | SKIPPED | 14 | 7,205,762 | 4.1 |
| dq_checks | SKIPPED | 24 | 4,024,920 | 1.6 |
