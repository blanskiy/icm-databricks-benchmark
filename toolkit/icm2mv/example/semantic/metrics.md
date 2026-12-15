# Metrics

One row per business metric. Table is the grain the metric is counted at; the metric view is built on it.
SQL is one aggregate expression, with every column written as `table.column`.
Synonyms are the other words people use for the metric (comma separated).

| Metric | Table | SQL | Definition | Synonyms |
| --- | --- | --- | --- | --- |
| Net revenue | lineitem | `SUM(CASE WHEN lineitem.l_returnflag <> 'R' THEN lineitem.l_extendedprice * (1 - lineitem.l_discount) END)` | Money kept after discount. Returned lines excluded. | net sales, revenue |
| Gross revenue | lineitem | `SUM(lineitem.l_extendedprice)` | List price before discount. Returned lines included. | list revenue |
| Gross margin | lineitem | `SUM(CASE WHEN lineitem.l_returnflag <> 'R' THEN lineitem.l_extendedprice * (1 - lineitem.l_discount) - partsupp.ps_supplycost * lineitem.l_quantity END)` | Net revenue minus the supply cost of what was sold. | margin, profit |
| Average order value | lineitem | `SUM(CASE WHEN lineitem.l_returnflag <> 'R' THEN lineitem.l_extendedprice * (1 - lineitem.l_discount) END) / COUNT(DISTINCT CASE WHEN lineitem.l_returnflag <> 'R' THEN lineitem.l_orderkey END)` | Net revenue per order. | AOV |
| On-time rate | lineitem | `1 - COUNT_IF(lineitem.l_receiptdate > lineitem.l_commitdate) / COUNT(*)` | Share of lines received by the promised date, as a fraction 0-1. | on time delivery |
| Return rate | lineitem | `COUNT_IF(lineitem.l_returnflag = 'R') / COUNT(*)` | Share of lines returned, as a fraction 0-1. | returns rate |
| Late lines | lineitem | `COUNT_IF(lineitem.l_receiptdate > lineitem.l_commitdate)` | Lines received after the promised date. | late deliveries |
| Order count | orders | `COUNT(DISTINCT orders.o_orderkey)` | Distinct orders. | number of orders, orders |
| Active orders | orders | `COUNT(DISTINCT orders.o_orderkey) FILTER (WHERE orders.o_orderstatus IN ('O', 'P'))` | Orders not yet fully shipped. | open orders |
| Customer count | customer | `COUNT(DISTINCT customer.c_custkey)` | Distinct customers. | number of customers, customers |
