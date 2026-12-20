# Changes in checkpoint v49

Risk: **review**

Rolls up 10 notes, through 0490. 10 ops. Topics touched: products. checkpoint.md is about 1857 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- products/premium_brand: was 'Premium brand = part with p_brand IN ('Brand#11','Brand#22') (SQL: p_brand IN ('Brand#11','Brand#22')). Decided 2026-06-05.' [F0029], now 'Premium brand = part with p_brand IN ('Brand#11','Brand#22','Brand#33') (SQL: p_brand IN ('Brand#11','Brand#22','Brand#33')). Brand#33 added 2027-11-19; was Brand#11 and Brand#22 only.' [F0082]. Why: Decision on 2027-11-19 (Ana and Raj): Brand#33 is now a premium brand. (0490-product-premium-33.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0481-question.md: Restates existing rules (gross margin follows net revenue, top-N ordering, customer region basis). Job-run table has no lasting fact.
- 0482-standup.md: Team logistics and job runs only. No business rule or lasting fact.
- 0483-run-log.md: Routine run log, DQ pass and job costs. No rule change.
- 0484-question.md: Restates existing rules (AOV is defined in metrics.md, gross margin follows net revenue, ship vs order date basis). No new fact.
- 0485-question.md: Restates existing rules (top-N ordering, ship vs order date basis). No new fact.
- 0486-one-off.md: Reconfirms existing rules: no currency conversion, 9000 list is one-off, SHIP not express, 3-decimal audit is one-time, Egypt follows nation table, top-N ordering. No rule change.
- 0487-standup.md: Standup logistics and a restated dashboard date-basis question. No lasting fact.
- 0488-standup.md: Standup logistics. Gold schema write denial is already recorded in access.gold_schema.
- 0489-question.md: Restates existing rules (top-N ordering, ship vs order date basis, AOV definition). No new fact.
