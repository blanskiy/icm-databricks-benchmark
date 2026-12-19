# Run log, 2026-03-09

Attendees: Ken, Mia.

- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 41 minutes. 972640 rows written. No errors.
- Job cost today: about 5 DBU. Within the daily limit.
- Idea: add a data dictionary page. Ken will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 26 | 7,498,178 | 5.8 |
| orders_extract | SKIPPED | 29 | 4,312,354 | 2.5 |
| customer_sync | OK | 11 | 262,850 | 4.6 |
| revenue_daily | OK | 14 | 7,060,232 | 3.6 |
