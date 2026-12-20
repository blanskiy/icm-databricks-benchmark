# Run log, 2027-05-13

Attendees: Raj, Sofia.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 40 minutes. 3060050 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Backlog grooming done. 6 items closed, 3 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 36 | 4,064,010 | 9.0 |
| late_lines_report | SKIPPED | 37 | 8,332,189 | 5.7 |
| revenue_daily | OK | 4 | 5,852,226 | 0.8 |
| dq_checks | OK | 27 | 6,157,819 | 5.3 |
| orders_extract | OK | 40 | 1,530,836 | 4.0 |
