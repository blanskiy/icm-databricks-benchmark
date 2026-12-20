# Changes in checkpoint v30

Risk: **review**

Rolls up 10 notes, through 0300. 10 ops. Topics touched: priority_accounts, team_ops. checkpoint.md is about 1151 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27), Omar (2026-07-02, 2026-10-07), Priya (2026-07-28, 2026-09-25, 2026-10-12), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05), Raj 2026-10-21.' [F0060], now 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27), Omar (2026-07-02, 2026-10-07, 2027-02-15), Priya (2026-07-28, 2026-09-25, 2026-10-12), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29), Lee (2026-09-21, 2026-10-22, 2027-01-05), Raj 2026-10-21.' [F0062]. Why: New denied write requests: Omar 2027-02-15, Dana 2027-02-24 (0291-access.md, 0298-access.md)
- team_ops/samples_tpch_access: was 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05 and 2027-01-19). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08).' [F0061], now 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05 and 2027-01-19). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15).' [F0063]. Why: Dana granted again 2027-02-15; Tom re-confirmed 2027-02-24 (0291-access.md, 0298-access.md)
- priority_accounts/priority_account_rule: was 'Priority account: c_acctbal > 7000 AND c_mktsegment IN ('BUILDING','MACHINERY'). The balance threshold was 5,000 before and is now 7,000.' [F0018], now 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). Balance threshold was 7,000 before (5,000 earlier); AUTOMOBILE segment added.' [F0064]. Why: Decision in note 0300: threshold raised to 8,000 and AUTOMOBILE segment added (0300-accounts-priority-8000.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0292-run-log.md: Routine run log, no rule change
- 0293-one-off.md: One-off list and repeats of existing rules (no currency conversion); no rule change
- 0294-standup.md: Routine standup, nothing lasting
- 0295-question.md: Questions answered per existing rules; nothing new
- 0296-standup.md: Routine standup, nothing lasting
- 0297-run-log.md: Routine run log; currency rule already recorded
- 0299-question.md: Questions answered per existing definitions; nothing new
