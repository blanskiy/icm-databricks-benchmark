# Run log, 2026-01-22

Attendees: Priya, Ken.

- Nightly revenue job ran in 31 minutes. 305757 rows written. No errors.
- Job cost today: about 28 DBU. Within the daily limit.
- The warehouse auto-stopped after 31 minutes idle, as configured.
- Q from Ken: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 38 | 1,866,260 | 8.5 |
| dq_checks | RETRY OK | 21 | 93,170 | 8.0 |
| region_rollup | OK | 6 | 1,245,241 | 2.8 |
| customer_sync | SKIPPED | 14 | 3,562,589 | 4.0 |
| late_lines_report | OK | 26 | 6,545,484 | 8.2 |
| returns_check | OK | 33 | 1,635,423 | 4.8 |
