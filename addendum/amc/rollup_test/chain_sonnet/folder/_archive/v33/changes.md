# Changes in checkpoint v33

Risk: **review**

Rolls up 10 notes, through 0330. 10 ops. Topics touched: net_revenue, team_ops. checkpoint.md is about 1223 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04, 2027-03-24), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27, 2027-03-23), Omar (2026-07-02, 2026-10-07, 2027-02-15), Priya (2026-07-28, 2026-09-25, 2026-10-12, 2027-03-19), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05, 2027-03-26), Raj (2026-10-21, 2027-03-15).' [F0067], now 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04, 2027-03-24), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27, 2027-03-23, 2027-04-01), Omar (2026-07-02, 2026-10-07, 2027-02-15, 2027-03-29), Priya (2026-07-28, 2026-09-25, 2026-10-12, 2027-03-19), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05, 2027-03-26), Raj (2026-10-21, 2027-03-15).' [F0069]. Why: New write-access denials: Omar 2027-03-29, Ana 2027-04-01. Rule unchanged. (0321-access.md, 0324-access.md)
- team_ops/samples_tpch_access: was 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27 (re-confirmed 2027-03-23). Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21, 2027-03-19, 2027-03-24), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14, 2027-03-15, 2027-03-26). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05 and 2027-01-19). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15).' [F0068], now 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27 (re-confirmed 2027-03-23). Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01, 2027-04-01). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24, 2027-03-29). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21, 2027-03-19, 2027-03-24), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14, 2027-03-15, 2027-03-26). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05 and 2027-01-19). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15).' [F0070]. Why: Re-confirmed grants: Tom 2027-03-29, Ken 2027-04-01. (0321-access.md, 0324-access.md)
- net_revenue/net_revenue_definition: was 'Net revenue = SUM(l_extendedprice * (1 - l_discount)) over ALL lines, including returned lines (no l_returnflag filter).' [F0014], now 'Net revenue = SUM(l_extendedprice * (1 - l_discount)) over lines EXCLUDING returned lines: WHERE l_returnflag <> 'R'. Reverses the earlier change (note 0060) that included returned lines.' [F0071]. Why: Finance decided net revenue excludes returned lines again. (0330-finance-net-excl-returns.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0322-one-off.md: One-off requests and Q&A only; no rule changed (priority list, 3 decimals, SHIP, euros all keep current rules).
- 0323-question.md: User Q&A and job runs; no rule decisions.
- 0325-one-off.md: One-off requests; no rule changes.
- 0326-one-off.md: One-off marketing list and Q&A; no rule changes.
- 0327-standup.md: Routine standup; nothing lasting.
- 0328-question.md: User Q&A restating existing rules; nothing new.
- 0329-planning.md: Undecided planning ideas only; no decisions.
