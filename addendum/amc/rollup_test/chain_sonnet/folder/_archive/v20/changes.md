# Changes in checkpoint v20

Risk: **review**

Rolls up 10 notes, through 0200. 10 ops. Topics touched: markets, team_ops. checkpoint.md is about 1062 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14), Dana 2026-05-20, Tom (2026-05-26, 2026-08-17), Sofia (2026-06-03, 2026-08-26, 2026-08-27), Ana 2026-07-01, Omar 2026-07-02, Priya (2026-07-28, 2026-09-25), Mia 2026-09-02, Lee 2026-09-21.' [F0042], now 'Analysts have read-only access to the gold schema. Write access requests are always denied. Denied so far: Ken (2026-05-19, 2026-08-13, 2026-09-14), Dana 2026-05-20, Tom (2026-05-26, 2026-08-17), Sofia (2026-06-03, 2026-08-26, 2026-08-27), Ana 2026-07-01, Omar (2026-07-02, 2026-10-07), Priya (2026-07-28, 2026-09-25), Mia (2026-09-02, 2026-10-05), Lee 2026-09-21.' [F0044]. Why: Write access denied again: Mia on 2026-10-05 and Omar on 2026-10-07. (0196-access.md, 0198-access.md)
- team_ops/samples_tpch_access: was 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12). Tom's request was granted on 2026-05-15, Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02) and Ana's on 2026-05-26 (re-confirmed). Omar's request was granted on 2026-06-17. Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17 and 2026-09-02). Dana's request was granted again on 2026-08-13.' [F0043], now 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05). Tom's request was granted on 2026-05-15, Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17. Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17 and 2026-09-02). Dana's request was granted again on 2026-08-13.' [F0045]. Why: Ken's read access re-granted 2026-10-05 and Ana's 2026-10-07. (0196-access.md, 0198-access.md)
- markets/core_markets: was 'Core markets are the customer nations UNITED STATES, GERMANY and JAPAN. Use the customer's nation (not the supplier's) for core market questions.' [F0012], now 'Core markets are the customer nations UNITED STATES, GERMANY, JAPAN and CHINA. Use the customer's nation (not the supplier's) for core market questions.' [F0046]. Why: Decision: CHINA joins the core markets. (0200-strategy-core-china.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0191-one-off.md: Ad hoc requests with no decisions; rules unchanged (SHIP not express, no currency conversion, rounding unchanged). Job runs are routine.
- 0192-one-off.md: Repeats of ad hoc requests with no decisions; no rule changes. Job runs are routine.
- 0193-standup.md: Routine standup, no lasting rule or fact.
- 0194-question.md: User Q&A that only restates existing rules; no change.
- 0195-marketing-core-list.md: One-off marketing list; the core markets rule did not change.
- 0197-planning.md: Ideas and undecided plans only; no decisions.
- 0199-standup.md: Routine standup, no lasting rule or fact.
