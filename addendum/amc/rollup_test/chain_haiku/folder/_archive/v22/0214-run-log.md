# Run log, 2026-10-29

Attendees: Mia, Ken.

- Job cost today: about 16 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 27 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 31 | 483,185 | 0.4 |
| region_rollup | RETRY OK | 20 | 8,384,830 | 3.2 |
| customer_sync | OK | 33 | 8,901,429 | 5.3 |
| late_lines_report | RETRY OK | 14 | 8,198,955 | 1.5 |
