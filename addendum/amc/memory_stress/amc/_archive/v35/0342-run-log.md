# Run log, 2027-04-27

Attendees: Dana, Priya.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 7 minutes. 336115 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Priya will pair with Dana on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 40 | 2,861,408 | 4.5 |
| priority_list | OK | 32 | 8,093,668 | 5.2 |
| express_kpis | RETRY OK | 21 | 8,935,993 | 3.0 |
| late_lines_report | SKIPPED | 23 | 8,422,532 | 0.2 |
