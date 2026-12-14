# Organization and ownership

Who owns each domain and how to raise issues. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

| Domain | Tables or files | Owner | Steward | Service level |
| --- | --- | --- | --- | --- |
| Sales | orders, lineitem | VP Sales Operations | Sales data steward | data by 06:00 local, 99% of days |
| Customer | customer | Head of CRM | Customer data steward | data by 06:00, 99% of days |
| Procurement | supplier, partsupp | Chief Procurement Officer | Procurement data steward | data by 07:00, 98% of days |
| Product | part | Head of Product Management | Catalog steward | weekly by Monday 06:00 |
| Reference | nation, region | Data platform lead | Platform steward | on change |
| Metrics | metrics.md, rules.md | Finance controller | Metrics steward | changes only outside hard close |

## Change process for definitions

1. Raise a request with the metrics steward, with the reason and the reports affected.
2. The finance controller approves outside a hard close.
3. The steward edits the single source file and records the change.
4. Dependent agents and dashboards pick up the change from that file; nothing else is edited by hand.

## Escalation

Data late: the domain owner. Definition unclear: the metrics steward. Access: the platform lead.

