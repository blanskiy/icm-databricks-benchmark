# Changes in checkpoint v13

Risk: **review**

Rolls up 10 notes, through 0130. 12 ops. Topics touched: customers, team_ops. checkpoint.md is about 1180 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0031 team_ops/proposal.nightly_job_time: Proposal (not decided): move the nightly job to 2 AM. Under discussion. Keep the current schedule until a note decides it. (0127-question.md)
- F0033 customers/vip_customer: VIP customer = customer with c_mktsegment = 'HOUSEHOLD' AND c_acctbal > 9000 (SQL: c_mktsegment = 'HOUSEHOLD' AND c_acctbal > 9000). Stable; no change planned. (0130-accounts-vip.md)

## Updated (1)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom).' [F0022], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Raj granted 2026-07-01.' [F0032]. Why: Raj was granted read access through the analysts group on 2026-07-01, so he is now a member. (0128-access.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0121-question.md: Restates existing rules (top-N ties, gross margin follows net revenue, customer region, analysts read access). Job run table is operational noise.
- 0122-question.md: Restates existing rules (region, gross margin, top-N, no currency conversion). AOV answer points to metrics.md, which is not in these notes, so no definition can be recorded. Job table is noise.
- 0123-standup.md: Standup logistics and job runs only. No lasting business rule or team fact.
- 0124-run-log.md: Routine run log: warehouse auto-stop, DBU cost, passed data quality checks. Nothing lasting.
- 0125-standup.md: Routine standup and job runs. Nothing lasting.
- 0126-run-log.md: Routine run log: a one-time retry from a network blip, auto-stop, passed checks. The data dictionary idea is not decided.
- 0127-question.md: Other content restates existing rules (gross margin, top-N, date basis). Only the 2 AM proposal was recorded, as a proposal key.
- 0128-access.md: Other items are already in the ledger: gold schema write denied, dashboard secret rotated. Job table is noise.
- 0129-access.md: Already in the ledger: dashboard secret rotation, Omar's gold schema write denial, Sofia's samples.tpch access (already listed). Job table is noise.
