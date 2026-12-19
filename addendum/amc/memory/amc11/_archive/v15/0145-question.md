# Questions from users, 2026-07-24

Attendees: Ken, Raj.

- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 39 | 5,406,315 | 0.3 |
| returns_check | OK | 28 | 566,952 | 8.4 |
| priority_list | SKIPPED | 29 | 7,356,878 | 7.8 |
| orders_extract | OK | 4 | 3,907,123 | 1.3 |
| region_rollup | OK | 18 | 4,558,403 | 7.1 |
