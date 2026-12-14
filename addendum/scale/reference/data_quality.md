# Data-quality policy

Checks run on every load of samples.tpch copies, what each protects, and what happens when one fails. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

| Check | What it protects | Test | Frequency | On failure |
| --- | --- | --- | --- | --- |
| Primary keys unique | Each table's key columns are unique. | `COUNT(*) = COUNT(DISTINCT key)` | daily | block load |
| Foreign keys resolve | Every l_orderkey has an order, every o_custkey a customer, every l_suppkey a supplier. | `anti-join count = 0` | daily | block load |
| Partsupp pairs resolve | Every (l_partkey, l_suppkey) has a partsupp row. | `anti-join count = 0` | daily | block load |
| Date order | l_shipdate <= l_receiptdate for every line. | `COUNT_IF(l_shipdate > l_receiptdate) = 0` | daily | warn |
| Order date before ship | o_orderdate <= l_shipdate for every line. | `join count of violations = 0` | daily | warn |
| Discount range | l_discount between 0 and 0.10. | `COUNT_IF(l_discount NOT BETWEEN 0 AND 0.10) = 0` | daily | block load |
| Tax range | l_tax between 0 and 0.08. | `COUNT_IF(l_tax NOT BETWEEN 0 AND 0.08) = 0` | daily | warn |
| Return flag domain | l_returnflag in R, A, N. | `COUNT_IF(l_returnflag NOT IN ('R','A','N')) = 0` | daily | block load |
| Return flag cut-off | No R or A on lines received after 1995-06-17 (a known property of the data, not an error). | `COUNT_IF(l_receiptdate > '1995-06-17' AND l_returnflag <> 'N') = 0` | weekly | document only |
| Order status consistent | o_orderstatus agrees with the line statuses of its lines. | `custom check` | weekly | warn |
| Segment domain | c_mktsegment in the five known segments. | `domain check` | weekly | warn |
| Ship mode domain | l_shipmode in the seven known modes. | `domain check` | weekly | warn |
| Row counts stable | Table row counts change by less than 1% between loads. | `compare with previous load` | daily | warn |
| Total price plausible | o_totalprice within 1% of SUM(extended price * (1 - discount) * (1 + tax)) of its lines. | `join and compare` | monthly | document only |

## Runbooks

### Primary keys unique

Protects: Each table's key columns are unique. Runs daily; on failure: block load. The on-call engineer reruns the test `COUNT(*) = COUNT(DISTINCT key)` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Foreign keys resolve

Protects: Every l_orderkey has an order, every o_custkey a customer, every l_suppkey a supplier. Runs daily; on failure: block load. The on-call engineer reruns the test `anti-join count = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Partsupp pairs resolve

Protects: Every (l_partkey, l_suppkey) has a partsupp row. Runs daily; on failure: block load. The on-call engineer reruns the test `anti-join count = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Date order

Protects: l_shipdate <= l_receiptdate for every line. Runs daily; on failure: warn. The on-call engineer reruns the test `COUNT_IF(l_shipdate > l_receiptdate) = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Order date before ship

Protects: o_orderdate <= l_shipdate for every line. Runs daily; on failure: warn. The on-call engineer reruns the test `join count of violations = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Discount range

Protects: l_discount between 0 and 0.10. Runs daily; on failure: block load. The on-call engineer reruns the test `COUNT_IF(l_discount NOT BETWEEN 0 AND 0.10) = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Tax range

Protects: l_tax between 0 and 0.08. Runs daily; on failure: warn. The on-call engineer reruns the test `COUNT_IF(l_tax NOT BETWEEN 0 AND 0.08) = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Return flag domain

Protects: l_returnflag in R, A, N. Runs daily; on failure: block load. The on-call engineer reruns the test `COUNT_IF(l_returnflag NOT IN ('R','A','N')) = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Return flag cut-off

Protects: No R or A on lines received after 1995-06-17 (a known property of the data, not an error). Runs weekly; on failure: document only. The on-call engineer reruns the test `COUNT_IF(l_receiptdate > '1995-06-17' AND l_returnflag <> 'N') = 0` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Order status consistent

Protects: o_orderstatus agrees with the line statuses of its lines. Runs weekly; on failure: warn. The on-call engineer reruns the test `custom check` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Segment domain

Protects: c_mktsegment in the five known segments. Runs weekly; on failure: warn. The on-call engineer reruns the test `domain check` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Ship mode domain

Protects: l_shipmode in the seven known modes. Runs weekly; on failure: warn. The on-call engineer reruns the test `domain check` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Row counts stable

Protects: Table row counts change by less than 1% between loads. Runs daily; on failure: warn. The on-call engineer reruns the test `compare with previous load` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.

### Total price plausible

Protects: o_totalprice within 1% of SUM(extended price * (1 - discount) * (1 + tax)) of its lines. Runs monthly; on failure: document only. The on-call engineer reruns the test `join and compare` on the staged copy, finds the offending rows with the same predicate, and compares them with the source extract. If the source is wrong, the domain owner fixes it there and the load is repeated; nobody edits published tables by hand. The incident is logged with the rows affected and the reports that would have been wrong.


## Severity

- **block load:** the new data is not published; the previous good copy stays live.
- **warn:** the data is published and the data owner gets a ticket within one business day.
- **document only:** a known property of the data. Analysts must know it; nothing is fixed.

## Known properties analysts must know

- Returns are only marked for lines received up to 1995-06-17. Later lines carry N.
- About a third of customers have no orders.
- o_shippriority is always 0.
- Comment columns are random text.

## Escalation

Report a suspected data problem to the data steward of the domain with the query, the expected result and the actual result. Do not patch data in a report; fix the source or document the issue.

