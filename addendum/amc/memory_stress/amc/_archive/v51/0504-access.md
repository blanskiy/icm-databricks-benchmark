# Access requests, 2027-12-09

Attendees: Tom, Priya.

- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 36 | 6,255,345 | 1.2 |
| returns_check | OK | 40 | 4,758,032 | 5.9 |
| orders_extract | OK | 38 | 2,522,480 | 1.8 |
| revenue_daily | OK | 8 | 8,305,862 | 0.8 |
