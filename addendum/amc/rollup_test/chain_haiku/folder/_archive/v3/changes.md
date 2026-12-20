# Changes in checkpoint v3

Risk: **review**

Rolls up 10 notes, through 0030. 9 ops. Topics touched: fiscal_year, lines, team_ops. checkpoint.md is about 734 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0015 lines/bulk_line: Bulk line = line with l_quantity >= 45 (SQL: l_quantity >= 45). (0025-ops-bulk-lines.md)
- F0016 fiscal_year/fy_start: Fiscal year starts 1 April (not 1 February). Fiscal year N runs from (N-1)-04-01 to N-03-31. Example: FY1995 = 1994-04-01 to 1995-03-31. (0030-finance-fiscal-april.md)

## Updated (1)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana).' [F0013], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar).' [F0017]. Why: Lee (0021) and Omar (0022) were granted read access via the analysts group. (0021-access.md, 0022-one-off.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0023-planning.md: Forecast view, data dictionary page, and 2 AM job move are undecided plans. AOV question points to metrics.md, which is not in the ledger.
- 0024-planning.md: Top-N ordering rule already recorded in other_rules.top_n_ranking. Other items are plans or routine job runs.
- 0026-run-log.md: Routine run log: data quality check, job timings, retry. No lasting rule.
- 0027-question.md: Answers repeat existing rules (date basis, region basis, gross margin). Routine retry and job runs.
- 0028-planning.md: Planning items (alert threshold review, forecast view, data dictionary) and routine job runs. No decision.
- 0029-run-log.md: Routine run log: row count checks, a test query timeout, retry. Calendar-vs-fiscal slide fix is no rule change.
