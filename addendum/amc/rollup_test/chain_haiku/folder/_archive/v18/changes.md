# Changes in checkpoint v18

Risk: **review**

Rolls up 10 notes, through 0180. 11 ops. Topics touched: orders, priority_accounts. checkpoint.md is about 1348 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0036 priority_accounts/balance_9000_list: One-off marketing campaign list of customers with balance over 9,000 (2026-09-08). This does NOT define priority accounts. Priority account rule is priority_accounts.definition. (0177-planning.md)

## Updated (1)
- orders/large_order: was 'Large order = order with o_totalprice over 300000 (SQL: o_totalprice > 300000). Use for every large-orders question.' [F0014], now 'Large order = order with o_totalprice over 350000 (SQL: o_totalprice > 350000). Decided 2026-09-11; replaces the old 300000 threshold. Use for every large-orders question.' [F0037]. Why: Decision on 2026-09-11 raised the large order threshold from 300000 to 350000. (0180-sales-large-350k.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0171-question.md: Q&A restating existing rules (customer region, gross margin follows net revenue); no new fact. Job timeout was a test query.
- 0172-standup.md: Standup logistics, job runs and planning items with no business rule.
- 0173-access.md: Dashboard secret rotation, read-only gold schema and samples.tpch access are already in the ledger. Fiscal-year slide fix needs no rule change.
- 0174-run-log.md: Run log: cost, retries and row counts only. Test-query timeout is not a rule.
- 0175-run-log.md: Run log. Top-10 nations ordering is already recorded in top_n_ranking.
- 0176-run-log.md: Run log: auto-stop, retry and row-count checks. Nothing lasting.
- 0178-one-off.md: Currency (no conversion), 3-decimal one-off audit report, fiscal-year slide fix and alert review; all already recorded or no rule change.
- 0179-question.md: Repeat Q&A: AOV and gross margin pointers, customer region basis and ship vs order date difference are already in the ledger.
- 0177-planning.md: Nightly job move to 2 AM is still under discussion; proposal.nightly_job_time stays as is. Balance list recorded as a one-off above.
