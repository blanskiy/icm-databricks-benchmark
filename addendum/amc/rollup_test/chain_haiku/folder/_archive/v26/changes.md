# Changes in checkpoint v26

Risk: **review**

Rolls up 10 notes, through 0260. 11 ops. Topics touched: lines. checkpoint.md is about 1434 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- lines/bulk_line: was 'Bulk line = line with l_quantity >= 45 (SQL: l_quantity >= 45).' [F0015], now 'Bulk line = line with l_quantity >= 40 (SQL: l_quantity >= 40). Decided 2027-01-01; replaces the old 45 threshold.' [F0043]. Why: Decision in 0260 sets bulk threshold to 40, replacing 45. (0260-ops-bulk-40.md)

## Dropped (1)
- F0035 lines/proposal.bulk_line_threshold: PROPOSAL, not decided: lower bulk line threshold from l_quantity >= 45 to >= 30. Keep 45 (bulk_line) until a note decides it.. Why: Proposal to lower to 30 is decided: threshold is 40 per 0260, so the 30 proposal is superseded.

## Skipped notes (9)
- 0251-run-log.md: Routine run log; gold-schema write denial is already recorded in team_ops access.gold_schema.
- 0252-standup.md: Standup and job runs; dashboard secret rotation is already recorded in team_ops dashboard_sp_rotation.
- 0253-access.md: Access requests and audit review; no new lasting fact. Gold-schema denial and samples.tpch grant already recorded.
- 0254-standup.md: Standup and routine job runs with no lasting rule or fact.
- 0255-question.md: Q&A restates existing rules: top_n_ranking, region_basis, gross_margin_basis, date_basis, and Tom's samples.tpch access already listed.
- 0256-run-log.md: Routine run log. Calendar-vs-fiscal slide error was fixed with no rule change; fy_start is unchanged.
- 0257-one-off.md: One-off 6,000 balance list does not define priority accounts (balance_6000_list already recorded). Egypt follows the nation table (egypt already recorded). Write denial already recorded.
- 0258-run-log.md: Routine run log. Ship-vs-order date explanation is already covered by other_rules date_basis.
- 0259-one-off.md: One-off 6,500 balance list does not define priority accounts. Egypt and currency rules already recorded (egypt, currency).
