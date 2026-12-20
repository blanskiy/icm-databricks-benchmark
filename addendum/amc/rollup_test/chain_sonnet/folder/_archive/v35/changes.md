# Changes in checkpoint v35

Risk: **review**

Rolls up 10 notes, through 0350. 9 ops. Topics touched: team_ops. checkpoint.md is about 1256 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04, 2027-03-24, 2027-04-16), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27, 2027-03-23, 2027-04-01), Omar (2026-07-02, 2026-10-07, 2027-02-15, 2027-03-29), Priya (2026-07-28, 2026-09-25, 2026-10-12, 2027-03-19, 2027-04-23), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05, 2027-03-26), Raj (2026-10-21, 2027-03-15).' [F0072], now 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04, 2027-03-24, 2027-04-16, 2027-04-26), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27, 2027-03-23, 2027-04-01), Omar (2026-07-02, 2026-10-07, 2027-02-15, 2027-03-29), Priya (2026-07-28, 2026-09-25, 2026-10-12, 2027-03-19, 2027-04-23, 2027-04-28), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05, 2027-03-26, 2027-05-03), Raj (2026-10-21, 2027-03-15).' [F0074]. Why: New write-access denials: Dana 2027-04-26, Priya 2027-04-28, Lee 2027-05-03. (0341-access.md, 0343-access.md, 0346-access.md)
- team_ops/samples_tpch_access: was 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27 (re-confirmed 2027-03-23). Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01, 2027-04-01, 2027-04-23). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24, 2027-03-29). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21, 2027-03-19, 2027-03-24), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14, 2027-03-15, 2027-03-26). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05, 2027-01-19 and 2027-04-16). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15, 2027-04-12).' [F0073], now 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27 (re-confirmed 2027-03-23, 2027-04-26). Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01, 2027-04-01, 2027-04-23). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24, 2027-03-29, 2027-05-03). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21, 2027-03-19, 2027-03-24, 2027-04-28), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14, 2027-03-15, 2027-03-26). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05, 2027-01-19 and 2027-04-16). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15, 2027-04-12).' [F0075]. Why: New read-access grants: Priya 2027-04-26, Mia 2027-04-28, Tom 2027-05-03. (0341-access.md, 0343-access.md, 0346-access.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0342-run-log.md: Routine run log, no rule or lasting fact.
- 0344-one-off.md: One-off requests; all existing rules (rounding, currency, express, fiscal year, nation table) explicitly unchanged.
- 0345-service-urgent-claim.md: Confirms the urgent order rule is unchanged ('2-HIGH' is not urgent).
- 0347-planning.md: Routine planning; the 2 AM move is only a possibility, not decided.
- 0348-planning.md: Routine planning and a Q&A with no rule change.
- 0349-run-log.md: Routine run log, no rule or lasting fact.
- 0350-run-log.md: Routine run log; the net revenue answer matches the existing rule.
