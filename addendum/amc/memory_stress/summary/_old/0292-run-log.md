# Run log, 2027-02-16

Attendees: Ana, Raj.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 10 minutes. 2035374 rows written. No errors.
- The warehouse auto-stopped after 10 minutes idle, as configured.
- Data quality check passed: no null ship dates, no negative prices.
- Job cost today: about 2 DBU. Within the daily limit.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 17 | 6,324,767 | 5.0 |
| revenue_daily | SKIPPED | 39 | 1,202,134 | 0.6 |
| dashboard_refresh | OK | 18 | 932,497 | 2.1 |
| late_lines_report | SKIPPED | 38 | 6,047,533 | 1.0 |
| customer_sync | OK | 15 | 2,568,407 | 9.2 |
| orders_extract | OK | 18 | 3,134,504 | 4.7 |
