# Metrics

OWNERS: finance controller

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
