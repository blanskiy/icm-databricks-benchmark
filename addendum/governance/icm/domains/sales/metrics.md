# Metrics: sales domain

OWNERS: VP sales operations

Inherits company/. Adds:

| Metric | Definition | SQL |
| --- | --- | --- |
| Active orders | Orders not yet fully shipped | `o_orderstatus IN ('O', 'P')` |
| Late line | Line received after the date promised | `l_receiptdate > l_commitdate` |
| On-time rate | Share of lines not late | `1 - late lines / all lines`, as a fraction 0-1 |
