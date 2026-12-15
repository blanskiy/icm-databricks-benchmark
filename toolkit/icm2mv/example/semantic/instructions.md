# Instructions

Rules a metric view cannot hold. They become the Genie Agent's text instruction.

- A year is a fiscal year unless the question says "calendar year": filter on the fiscal_year dimension.
- Revenue, margin, late and return metrics are dated by ship date.
- A sale's region is the customer's region, not the supplier's, unless the question says supplier.
- Money: round to 2 decimals. Rates: fraction 0-1, rounded to 4 decimals.
- Top-N: order by the metric descending, break ties by the key ascending.
- Return only the columns the question asks for, in the order asked.
- When a question names a metric, use MEASURE() of that measure. Never recompute it from raw columns.
