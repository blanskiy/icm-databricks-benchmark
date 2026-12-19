# Run log, 2028-02-21

Attendees: Ken, Mia.

- Nightly revenue job ran in 39 minutes. 1694691 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 26 | 4,832,426 | 6.9 |
| late_lines_report | SKIPPED | 28 | 6,226,233 | 4.8 |
| returns_check | OK | 31 | 225,247 | 4.4 |
| customer_sync | SKIPPED | 31 | 5,580,515 | 2.7 |
