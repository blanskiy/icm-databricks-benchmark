# Changes in checkpoint v25

Risk: **review**

Rolls up 10 notes, through 0250. 10 ops. Topics touched: express_shipping. checkpoint.md is about 1464 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- express_shipping/express_modes: was 'Express ship modes: AIR, REG AIR (SQL: l_shipmode IN ('AIR','REG AIR')). FOB is not express. SHIP is not express (open question, see question.ship_as_express).' [F0025], now 'Express ship modes: AIR only (SQL: l_shipmode = 'AIR'). REG AIR is NOT express (standard). FOB is not express. SHIP is not express (open question, see question.ship_as_express).' [F0042]. Why: Sales decided 2026-12-18 that express shipping is AIR only; REG AIR moves to standard. (0250-sales-express-air-only.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0241-one-off.md: Ad hoc repeats of existing rules (dollars, SHIP not express, Egypt, 3-decimal one-off, 9000 one-off list) and job stats. No new lasting rule.
- 0242-standup.md: Standup logistics and job stats. Nothing lasting.
- 0243-one-off.md: Repeats existing rules (calendar vs fiscal year, 3-decimal one-off, SHIP, euros, Egypt). Job stats only.
- 0244-planning.md: 2 AM nightly job move is still under discussion, already tracked as proposal.nightly_job_time. Rest is planning and job stats.
- 0245-run-log.md: Run log and job stats. No rule or access change.
- 0246-access.md: samples.tpch read access (Raj) and dashboard secret rotation are already recorded in team_ops. No new fact.
- 0247-one-off.md: One-off 4,000 balance list does not define priority accounts (already covered by priority_accounts.definition). Repeats existing rules and job stats.
- 0248-question.md: Q&A that restates existing rules (ship-date vs order-date basis, top-N ties, gross margin follows net revenue, AOV). No new rule.
- 0249-run-log.md: Run log and data quality check. Nothing lasting.
