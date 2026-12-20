# Changes in checkpoint v51

Risk: **review**

Rolls up 10 notes, through 0510. 7 ops. Topics touched: team_ops. checkpoint.md is about 1028 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14, 2026-11-05, 2027-06-21, 2027-07-14), Dana (2026-05-20, 2026-10-27, 2027-02-01, 2027-02-24, 2027-03-04, 2027-03-24, 2027-04-16, 2027-04-26, 2027-06-29), Tom (2026-05-26, 2026-08-17, 2026-10-14, 2026-10-19), Sofia (2026-06-03, 2026-08-26, 2026-08-27, 2027-01-08, 2027-01-13), Ana (2026-07-01, 2026-10-16, 2027-01-27, 2027-03-23, 2027-04-01), Omar (2026-07-02, 2026-10-07, 2027-02-15, 2027-03-29, 2027-06-24), Priya (2026-07-28, 2026-09-25, 2026-10-12, 2027-03-19, 2027-04-23, 2027-04-28), Mia (2026-09-02, 2026-10-05, 2026-11-23, 2027-01-29, 2027-07-12), Lee (2026-09-21, 2026-10-22, 2027-01-05, 2027-03-26, 2027-05-03), Raj (2026-10-21, 2027-03-15, 2027-11-26).' [F0090], now 'Analysts have read-only access to the gold schema. Write access requests are always denied, for everyone (Ken, Dana, Tom, Sofia, Ana, Omar, Priya, Mia, Lee, Raj). Latest denials: Omar 2027-12-06, Ana 2027-12-08, Priya 2027-12-09, Sofia 2027-12-14, Raj 2027-12-16. Individual denial dates are no longer tracked.' [F0093]. Why: New denials fit the existing rule. Compacted the per-person date list to keep the checkpoint under the size limit. (0501-access.md, 0503-access.md, 0504-access.md, 0507-access.md, 0509-access.md)
- team_ops/samples_tpch_access: was 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Priya's request was granted on 2027-01-27 (re-confirmed 2027-03-23, 2027-04-26, 2027-05-31, 2027-11-29). Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27, 2027-03-01, 2027-04-01, 2027-04-23). Tom's request was granted on 2026-05-15 (re-confirmed 2027-01-05, 2027-02-24, 2027-03-29, 2027-05-03). Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21, 2027-03-19, 2027-03-24, 2027-04-28, 2027-06-04), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21, 2027-02-01, 2027-03-04, 2027-06-21, 2027-07-15) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07, 2027-06-29, 2027-06-30, 2027-10-06). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14, 2027-03-15, 2027-03-26, 2027-07-02, 2027-07-12). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02, 2026-11-05, 2027-01-19, 2027-04-16, 2027-06-24, 2027-07-13 and 2027-11-26). Dana's request was granted again on 2026-08-13 (and again 2026-10-30, 2027-01-08, 2027-02-15, 2027-04-12, 2027-10-05).' [F0091], now 'Priya, Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Read requests are granted. Latest grants: Dana 2027-12-06, Omar 2027-12-08, Tom 2027-12-09, Mia 2027-12-14, Ana 2027-12-16. Individual grant and re-confirmation dates are no longer tracked.' [F0094]. Why: New grants fit the existing access. Compacted the per-person date history to keep the checkpoint under the size limit. (0501-access.md, 0503-access.md, 0504-access.md, 0507-access.md, 0509-access.md)

## Dropped (0)
- none

## Skipped notes (5)
- 0502-planning.md: Undecided ideas (forecast view, 2 AM job move) and routine job runs. No decided rule.
- 0505-question.md: Q&A that restates existing rules (customer region, net revenue) plus job runs. No rule change.
- 0506-question.md: Q&A that restates existing rules plus routine job runs. Nothing new.
- 0508-question.md: Q&A that restates existing rules plus routine job runs. Nothing new.
- 0510-standup.md: Routine standup and job runs. No lasting rule.
