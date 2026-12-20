# Run log, 2027-05-07

Attendees: Dana, Priya.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 18 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- The warehouse auto-stopped after 18 minutes idle, as configured.
- Job cost today: about 3 DBU. Within the daily limit.
- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 13 | 7,547,858 | 4.7 |
| orders_extract | RETRY OK | 26 | 4,726,403 | 1.4 |
| late_lines_report | OK | 28 | 5,923,948 | 4.6 |
| priority_list | OK | 29 | 6,592,626 | 3.0 |
| region_rollup | RETRY OK | 37 | 1,002,691 | 5.8 |
| dashboard_refresh | OK | 24 | 3,543,047 | 3.4 |
