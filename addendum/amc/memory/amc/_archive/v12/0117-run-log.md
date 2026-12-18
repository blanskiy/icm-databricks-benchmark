# Run log, 2026-06-16

Attendees: Priya, Omar.

- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 45 minutes. 3895319 rows written. No errors.
- The warehouse auto-stopped after 45 minutes idle, as configured.
- Job cost today: about 16 DBU. Within the daily limit.
- Idea: add a data dictionary page. Priya will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 20 | 4,983,016 | 1.7 |
| region_rollup | SKIPPED | 12 | 4,896,054 | 9.1 |
| late_lines_report | SKIPPED | 28 | 8,325,821 | 5.3 |
| priority_list | OK | 17 | 7,644,417 | 1.7 |
