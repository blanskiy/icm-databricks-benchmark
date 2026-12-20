# Changes in checkpoint v6

Risk: **review**

Rolls up 10 notes, through 0060. 9 ops. Topics touched: net_revenue, other_rules, team_ops. checkpoint.md is about 895 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0023 net_revenue/definition: SUM(l_extendedprice * (1 - l_discount)) over ALL lines, including returned lines. Returns are not deducted. (0060-finance-net-incl-returns.md)

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia).' [F0019], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom).' [F0022]. Why: Tom granted read access via the analysts group (0055). Sofia's grant (0053) is already listed. (0053-standup.md, 0055-planning.md)
- other_rules/gross_margin_basis: was 'Gross margin is net of returns. It follows the net revenue definition.' [F0003], now 'Gross margin follows the net revenue definition (net_revenue.definition): returned lines are included, not deducted.' [F0024]. Why: Finance decided net revenue now includes returned lines (0060), so gross margin is no longer net of returns. (0059-question.md, 0060-finance-net-incl-returns.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0051-question.md: Q&A and job runs only. AOV definition lives in metrics.md, which is not in this folder. Top-N, date basis and one-off rounding are already recorded.
- 0052-planning.md: Planning and backlog items. Nightly job move is only a proposal. Region basis already recorded.
- 0054-one-off.md: SHIP-as-express stays undecided (keep current rule). Egypt, calendar-vs-fiscal year and no currency conversion are already recorded. AOV answer points to metrics.md.
- 0056-planning.md: Backlog counts, alerting review and regional dashboard work. Nothing lasting.
- 0057-one-off.md: Balance-over-4,000 marketing list is one-off and does not change priority accounts. SHIP, Egypt and calendar-year items need no change.
- 0058-question.md: Q&A on AOV, date basis and region. Dashboard service principal rotation already recorded.
