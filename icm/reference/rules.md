# Rules

Rules every answer must follow. Every arm uses this text.

## Segments
- **Region groups:** Americas = `AMERICA`. EMEA = `EUROPE`, `MIDDLE EAST`, `AFRICA`. APAC = `ASIA`.
- **Priority accounts:** customers with `c_acctbal > 5000` in segment `BUILDING` or `MACHINERY`.
- **Express shipping:** `l_shipmode IN ('AIR', 'REG AIR')`. Everything else is standard.
- A sale's region is the **customer's** region, not the supplier's, unless the question says supplier.

## Output
- Money: round to 2 decimals.
- Rates: fraction 0-1, rounded to 4 decimals.
- Top-N: order by the metric descending, break ties by the key ascending (for example `n_nationkey`).
- Return only the columns the question asks for, in the order asked.

## Safety
- Read-only. Only `SELECT` on `samples.tpch`.
- Never guess a definition. If a term is not in metrics.md or here, say so.
