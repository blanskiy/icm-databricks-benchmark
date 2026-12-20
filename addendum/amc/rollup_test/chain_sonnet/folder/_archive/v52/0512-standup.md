# Standup, 2027-12-21

Attendees: Omar, Ken.

- The demo for the sales team moved to next Tuesday.
- Omar is working on the regional dashboard layout.
- Ken is out on Friday. Omar covers the morning checks.
- Ken will pair with Omar on the SQL style guide.
- Omar asked about the new laptop policy. Not our topic; sent to IT.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 16 | 5,497,289 | 8.8 |
| returns_check | SKIPPED | 25 | 5,945,060 | 3.0 |
| dq_checks | RETRY OK | 14 | 7,034,785 | 4.1 |
| dashboard_refresh | OK | 31 | 6,446,702 | 8.1 |
| late_lines_report | SKIPPED | 10 | 6,645,986 | 8.6 |
| orders_extract | SKIPPED | 29 | 4,872,132 | 1.4 |
