# Changes in checkpoint v25

Risk: **review**

Rolls up 10 notes, through 0250. 10 ops. Topics touched: express_shipping, team_ops. checkpoint.md is about 1119 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/samples_tpch_access: was 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27). Tom's request was granted on 2026-05-15, Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02 and 2026-11-05). Dana's request was granted again on 2026-08-13 (and again 2026-10-30).' [F0051], now 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12, 2026-10-05, 2026-10-22, 2026-10-27). Tom's request was granted on 2026-05-15, Mia's on 2026-05-19 (re-confirmed, and again 2026-09-21), Sofia's on 2026-05-20 (re-confirmed 2026-07-02, 2026-10-21) and Ana's on 2026-05-26 (re-confirmed, and again 2026-10-07). Omar's request was granted on 2026-06-17 (re-confirmed 2026-10-14). Raj's request was granted on 2026-07-01 (re-confirmed 2026-09-25, and again 2026-12-14). Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28, 2026-08-17, 2026-09-02 and 2026-11-05). Dana's request was granted again on 2026-08-13 (and again 2026-10-30).' [F0053]. Why: Raj's read access to samples.tpch re-confirmed on 2026-12-14. (0246-access.md)
- express_shipping/express_modes: was 'Express ship modes: AIR and REG AIR only (l_shipmode IN ('AIR','REG AIR')). FOB is NOT express (FOB change reverted). SHIP is not express.' [F0016], now 'Express ship mode: AIR only (l_shipmode = 'AIR'). REG AIR is now standard, NOT express. FOB is NOT express. SHIP is not express.' [F0054]. Why: Decision: express shipping is now AIR only; REG AIR moves to standard. (0250-sales-express-air-only.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0241-one-off.md: One-off requests and job runs; no rule changes (currency rule unchanged, SHIP not express, priority rule unchanged).
- 0242-standup.md: Routine standup, no lasting rule.
- 0243-one-off.md: One-off requests and job runs; no rule changes.
- 0244-planning.md: Undecided ideas and routine planning; no decision.
- 0245-run-log.md: Routine run log.
- 0247-one-off.md: One-off list and repeated requests; no rule changes.
- 0248-question.md: User Q&A, no new rule.
- 0249-run-log.md: Routine run log; SHIP express question had no decision.
