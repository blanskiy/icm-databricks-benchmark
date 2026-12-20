# Changes in checkpoint v33

Risk: **review**

Rolls up 10 notes, through 0330. 10 ops. Topics touched: net_revenue, other_rules, team_ops. checkpoint.md is about 1541 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Raj granted 2026-07-01. Lee granted 2027-01-19. Priya granted 2027-01-27. Sofia granted 2027-02-01 (asked again and granted 2027-03-04). Ken granted 2027-03-01.' [F0047], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29.' [F0049]. Why: Added access grants for Tom (2027-03-29) and Ken (2027-04-01). Gold-schema write denials and dashboard secret rotation are already recorded. (0321-access.md, 0324-access.md)
- net_revenue/definition: was 'SUM(l_extendedprice * (1 - l_discount)) over ALL lines, including returned lines. Returns are not deducted.' [F0023], now 'SUM(l_extendedprice * (1 - l_discount)) over lines WHERE l_returnflag <> 'R'. Returned lines are EXCLUDED (not counted).' [F0050]. Why: Finance decided 2027-04-09 that net revenue excludes returned lines again (l_returnflag <> 'R'). Reverses the earlier include-returns change. (0330-finance-net-excl-returns.md)
- other_rules/gross_margin_basis: was 'Gross margin follows the net revenue definition (net_revenue.definition): returned lines are included, not deducted.' [F0024], now 'Gross margin follows the net revenue definition (net_revenue.definition): returned lines (l_returnflag = 'R') are excluded.' [F0051]. Why: Gross margin follows net revenue, which now excludes returned lines. (0330-finance-net-excl-returns.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0322-one-off.md: Egypt nation-table rule, 3-decimal audit report, SHIP not express, balance-6000 one-off list, no currency conversion, customer-based region: all already recorded.
- 0323-question.md: Ship vs order date basis, top-10 tie rule: already recorded. Gross margin answer is covered by the gross_margin_basis update.
- 0325-one-off.md: Repeat of 3-decimal audit, SHIP-express and euro requests (already recorded). Calendar-vs-fiscal slide fix, no rule change.
- 0326-one-off.md: Balance-6500 one-off list (already recorded as not defining priority accounts), Egypt, SHIP, and slide fix. No rule change.
- 0327-standup.md: Standup logistics, laptop policy, SQL style pairing, and a network-blip retry. Nothing lasting for rules or team facts.
- 0328-question.md: AOV answer points to metrics.md, whose definition is not in the ledger or this note, so no fact can be recorded. Other Q&A already recorded; gross margin covered by the update above.
- 0329-planning.md: Forecast view has no dates. Nightly job move to 2 AM is still undecided, so proposal.nightly_job_time stays unchanged.
