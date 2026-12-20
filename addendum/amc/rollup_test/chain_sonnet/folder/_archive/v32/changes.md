# Changes in checkpoint v32

Risk: **review**

Rolls up 10 notes, through 0320. 7 ops. Topics touched: team_ops. checkpoint.md is about 1194 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27), Omar (2026-07-02, 2026-10-07, 2027-02-15), Priya (2026-07-28, 2026-09-25, 2026-10-12), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05), Raj 2026-10-21.' [F0065], now 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04, 2027-03-24), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27, 2027-03-23), Omar (2026-07-02, 2026-10-07, 2027-02-15), Priya (2026-07-28, 2026-09-25, 2026-10-12, 2027-03-19), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05, 2027-03-26), Raj (2026-10-21, 2027-03-15).' [F0067]. Why: New write-access denials logged; rule unchanged (read-only). (0311-access.md, 0315-access.md, 0317-access.md, 0318-access.md, 0320-access.md)
- team_ops/samples_tpch_access: was 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05 and 2027-01-19). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15).' [F0066], now 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27 (re-confirmed 2027-03-23). Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21, 2027-03-19, 2027-03-24), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14, 2027-03-15, 2027-03-26). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05 and 2027-01-19). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15).' [F0068]. Why: New read-access grants logged for Omar, Mia and Priya; access unchanged. (0311-access.md, 0315-access.md, 0317-access.md, 0318-access.md, 0320-access.md)

## Dropped (0)
- none

## Skipped notes (5)
- 0312-one-off.md: One-off requests and undecided questions; no rule change (3-decimal report is one-time, SHIP express not decided, nation table followed as is).
- 0313-question.md: User Q&A pointing to metrics.md, plus a secret rotation; nothing lasting.
- 0314-run-log.md: Routine run log; region answer already in ledger (region_is_customer).
- 0316-standup.md: Routine standup chatter and job table.
- 0319-question.md: User Q&A pointing to metrics.md and a transient retry; nothing lasting.
