# Metrics

Business metric definitions for the TPC-H company. Every arm uses this text.

| Metric | Definition | SQL |
| --- | --- | --- |
| Net revenue | Money kept after discount, returned lines excluded | `SUM(l_extendedprice * (1 - l_discount))` where `l_returnflag <> 'R'` |
| Gross revenue | List price before discount, returned lines included | `SUM(l_extendedprice)` |
| Gross margin | Net revenue minus supply cost of what was sold | net revenue − `SUM(ps_supplycost * l_quantity)`, join `partsupp` on part and supplier |
| Order count | Distinct orders | `COUNT(DISTINCT o_orderkey)` |
| Active orders | Orders not yet fully shipped | `o_orderstatus IN ('O', 'P')` |
| Average order value (AOV) | Net revenue per order | net revenue / `COUNT(DISTINCT l_orderkey)` over the same lines |
| Late line | Line received after the date promised | `l_receiptdate > l_commitdate` |
| On-time rate | Share of lines not late | `1 - late lines / all lines`, as a fraction 0-1 |
| Return rate | Share of lines returned | `COUNT_IF(l_returnflag = 'R') / COUNT(*)` |

## Time

- **Revenue, margin, late and return metrics are dated by ship date** (`l_shipdate`).
- **Order count and AOV by period are dated by order date** (`o_orderdate`) only when the question says "orders placed".
- **"Year" means fiscal year** unless the question says "calendar year".
- **Fiscal year N runs 1 Mar of N-1 to the end of Feb of N.** FY1995 = 1994-03-01 to 1995-02-28.
  SQL: `YEAR(ADD_MONTHS(l_shipdate, 10)) = 1995`.
