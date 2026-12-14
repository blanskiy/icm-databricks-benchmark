# Rules: sales domain

OWNERS: VP sales operations

Inherits company/. Adds:

## Segments
- **Region groups:** Americas = `AMERICA`. EMEA = `EUROPE`, `MIDDLE EAST`, `AFRICA`. APAC = `ASIA`.
- **Priority accounts:** customers with `c_acctbal > 5000` in segment `BUILDING` or `MACHINERY`.
- **Express shipping:** `l_shipmode IN ('AIR', 'REG AIR')`. Everything else is standard.
- A sale's region is the **customer's** region, not the supplier's, unless the question says supplier.
