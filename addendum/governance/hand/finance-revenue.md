# finance-revenue

Purpose: revenue, gross margin, average order value and return rate for finance reporting.

# Metrics

Company-wide metric definitions. Every agent inherits them.

| Metric | Definition | SQL |
| --- | --- | --- |
| Net revenue | Money kept after discount, returned lines excluded | `SUM(l_extendedprice * (1 - l_discount))` where `l_returnflag <> 'R'` |
| Gross revenue | List price before discount, returned lines included | `SUM(l_extendedprice)` |
| Order count | Distinct orders | `COUNT(DISTINCT o_orderkey)` |

## Time

- **Revenue, margin, late and return metrics are dated by ship date** (`l_shipdate`).
- **Order count and AOV by period are dated by order date** (`o_orderdate`) only when the question says "orders placed".
- **"Year" means fiscal year** unless the question says "calendar year".
- **Fiscal year N runs 1 Feb of N-1 to 31 Jan of N.** FY1995 = 1994-02-01 to 1995-01-31.
  SQL: `YEAR(ADD_MONTHS(l_shipdate, 11)) = 1995`.

# Metrics: finance domain

Inherits company/. Adds:

| Metric | Definition | SQL |
| --- | --- | --- |
| Gross margin | Net revenue minus supply cost of what was sold | net revenue − `SUM(ps_supplycost * l_quantity)`, join `partsupp` on part and supplier |
| Average order value (AOV) | Net revenue per order | net revenue / `COUNT(DISTINCT l_orderkey)` over the same lines |
| Return rate | Share of lines returned | `COUNT_IF(l_returnflag = 'R') / COUNT(*)` |

# Rules

Rules every answer must follow.

## Output
- Money: round to 2 decimals.
- Rates: fraction 0-1, rounded to 4 decimals.
- Top-N: order by the metric descending, break ties by the key ascending (for example `n_nationkey`).
- Return only the columns the question asks for, in the order asked.

## Safety
- Read-only. Only `SELECT` on `samples.tpch`.
- Never guess a definition. If a term is not in metrics.md or here, say so.

# Schema: samples.tpch

| Table | Grain | Key columns | Useful columns |
| --- | --- | --- | --- |
| `lineitem` | One line of an order | `l_orderkey`, `l_linenumber` | `l_partkey`, `l_suppkey`, `l_quantity`, `l_extendedprice`, `l_discount`, `l_returnflag`, `l_shipdate`, `l_commitdate`, `l_receiptdate`, `l_shipmode` |
| `orders` | One order | `o_orderkey` | `o_custkey`, `o_orderstatus`, `o_totalprice`, `o_orderdate`, `o_orderpriority` |
| `customer` | One customer | `c_custkey` | `c_name`, `c_nationkey`, `c_acctbal`, `c_mktsegment` |
| `supplier` | One supplier | `s_suppkey` | `s_name`, `s_nationkey` |
| `part` | One part | `p_partkey` | `p_name`, `p_brand`, `p_type`, `p_size` |
| `partsupp` | One part from one supplier | `ps_partkey`, `ps_suppkey` | `ps_supplycost`, `ps_availqty` |
| `nation` | One country | `n_nationkey` | `n_name`, `n_regionkey` |
| `region` | One region | `r_regionkey` | `r_name` |

## Joins
- `lineitem.l_orderkey = orders.o_orderkey`
- `orders.o_custkey = customer.c_custkey`
- `customer.c_nationkey = nation.n_nationkey`, `nation.n_regionkey = region.r_regionkey`
- `lineitem.l_suppkey = supplier.s_suppkey`
- `lineitem.l_partkey = partsupp.ps_partkey AND lineitem.l_suppkey = partsupp.ps_suppkey`
- `lineitem.l_partkey = part.p_partkey`

Data covers ship dates from 1992 to 1998.
