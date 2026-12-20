# Changes in checkpoint v54

Risk: **review**

Rolls up 10 notes, through 0540. 11 ops. Topics touched: rounding_output. checkpoint.md is about 1554 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0068 rounding_output/rate_rounding: Round rates (on-time rate, return rate, shares) to 3 decimals, e.g. ROUND(x, 3), not 4. Decided by finance 2028-01-28. (0540-finance-rate-decimals.md)

## Updated (1)
- rounding_output/money_rounding: was 'Round money amounts to whole dollars (0 decimals), e.g. ROUND(x, 0). Decided 2027-12-03. Rates are not affected.' [F0064], now 'Round money amounts to whole dollars (0 decimals), e.g. ROUND(x, 0). Decided 2027-12-03. Rates follow rate_rounding (3 decimals).' [F0069]. Why: Clarify that rates now have their own 3-decimal rule. (0540-finance-rate-decimals.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0531-access.md: Routine access requests; Mia's read access is already recorded, and Raj's write request was denied under the existing read-only rule.
- 0532-standup.md: Standup chatter. SHIP as express was not decided, so the current rule stays.
- 0533-run-log.md: Run log with nothing lasting.
- 0534-one-off.md: One-off list and answers that restate existing rules. No rule changes.
- 0535-access.md: Routine access requests that follow existing rules; the slide fix is not a rule change.
- 0536-one-off.md: One-off 3-decimal report and other items that change no rules.
- 0537-planning.md: Nightly job move is only discussed. The existing proposal key already covers it, and nothing was decided.
- 0538-standup.md: Standup chatter. The top-N answer restates an existing rule.
- 0539-standup.md: Standup chatter. The region answer restates an existing rule.
