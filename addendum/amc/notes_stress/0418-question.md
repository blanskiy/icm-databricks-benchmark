# Questions from users, 2027-08-11

Attendees: Tom, Ken.

- Q from Ken: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Tom asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 29 | 8,492,403 | 2.6 |
| orders_extract | SKIPPED | 39 | 8,886,894 | 7.8 |
| region_rollup | OK | 23 | 5,682,941 | 7.2 |
| express_kpis | RETRY OK | 27 | 4,727,194 | 5.3 |
| dashboard_refresh | OK | 39 | 7,379,843 | 2.6 |
