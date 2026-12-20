# Ad hoc requests, 2027-08-12

Attendees: Mia, Omar.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Q from Mia: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 24 | 6,278,912 | 0.4 |
| region_rollup | OK | 13 | 4,295,991 | 1.5 |
| express_kpis | OK | 28 | 8,368,331 | 7.0 |
| dq_checks | RETRY OK | 20 | 4,553,260 | 8.9 |
