# Access policy

Who may read what, and how automated agents must behave. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

| Role | Grants | Purpose |
| --- | --- | --- |
| analyst | SELECT on samples.tpch | All eight tables. No write access anywhere. |
| finance | SELECT on samples.tpch, finance reporting schemas | Revenue, margin and supply cost reporting. |
| procurement | SELECT on supplier, partsupp, part, lineitem | Supplier and offer analysis. |
| customer_service | SELECT on orders, lineitem, customer (address and phone masked) | Order tracking and delivery questions. |
| data_engineering | MODIFY on staging schemas only | Loads and quality checks. Never edits samples.tpch. |
| agent | SELECT on samples.tpch through a SQL warehouse | Automated assistants. Read-only, one SELECT per call, no DDL or DML. |

## Personal data

- c_name, c_address and c_phone identify a customer. Show them only when a question asks for named customers; never export them in bulk.
- Supplier names may be shown freely; they are business contacts.

## Agent rules

- Read-only. One SELECT per call. No temporary tables, no DDL, no DML.
- Queries must finish within 60 seconds on the shared warehouse; aggregate in SQL, do not pull raw rows to aggregate elsewhere.
- Log every query with the question that caused it.
- When a definition is missing, say so instead of inventing one (rules.md).

## Retention

Query logs are kept for 90 days. Result extracts sent outside the platform must be approved by the data owner of every table they draw on.

