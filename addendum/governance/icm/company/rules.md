# Rules

OWNERS: finance controller (output), data platform lead (safety)

Rules every answer must follow.

## Output
- Money: round to 2 decimals.
- Rates: fraction 0-1, rounded to 4 decimals.
- Top-N: order by the metric descending, break ties by the key ascending (for example `n_nationkey`).
- Return only the columns the question asks for, in the order asked.

## Safety
- Read-only. Only `SELECT` on `samples.tpch`.
- Never guess a definition. If a term is not in metrics.md or here, say so.
