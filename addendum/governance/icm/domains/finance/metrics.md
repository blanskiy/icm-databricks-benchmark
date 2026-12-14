# Metrics: finance domain

OWNERS: finance controller

Inherits company/. Adds:

| Metric | Definition | SQL |
| --- | --- | --- |
| Gross margin | Net revenue minus supply cost of what was sold | net revenue − `SUM(ps_supplycost * l_quantity)`, join `partsupp` on part and supplier |
| Average order value (AOV) | Net revenue per order | net revenue / `COUNT(DISTINCT l_orderkey)` over the same lines |
| Return rate | Share of lines returned | `COUNT_IF(l_returnflag = 'R') / COUNT(*)` |
