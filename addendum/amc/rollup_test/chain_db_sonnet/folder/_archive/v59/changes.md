# Changes in checkpoint v59

Risk: **review**

Rolls up 10 notes, through 0590. 11 ops. Topics touched: late_lines, team_ops. checkpoint.md is about 1624 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access was denied (Omar 2027-02-15, Dana 2027-02-24 re-denied, Priya 2028-02-08, Ana 2028-02-16, 2028-02-22 and 2028-02-24, Sofia 2028-02-23 and 2028-03-13, Raj 2028-03-22).' [F0076], now 'Analysts have read-only access to the gold schema. Write access was denied (Omar 2027-02-15, Dana 2027-02-24 re-denied, Priya 2028-02-08 and 2028-04-05, Ana 2028-02-16, 2028-02-22 and 2028-02-24, Sofia 2028-02-23 and 2028-03-13, Raj 2028-03-22).' [F0078]. Why: Priya's write access request was denied again on 2028-04-05. (0588-access.md)
- team_ops/samples_tpch_access_ana: was 'Ana was granted read access to samples.tpch through the analysts group (re-confirmed 2026-10-07, 2027-10-06, 2028-02-23).' [F0073], now 'Ana was granted read access to samples.tpch through the analysts group (re-confirmed 2026-10-07, 2027-10-06, 2028-02-23, 2028-04-05).' [F0079]. Why: Ana's read access was granted again on 2028-04-05. (0588-access.md)
- late_lines/late_line_def: was 'Late line: received MORE than 3 days after the commit date. l_receiptdate > DATE_ADD(l_commitdate, 3). On-time rate follows the same rule.' [F0055], now 'Late line: received MORE than 1 day after the commit date (grace period 1 day). l_receiptdate > DATE_ADD(l_commitdate, 1). On-time rate follows the same rule.' [F0080]. Why: Decision: the late grace period changed from 3 days to 1 day. (0590-ops-late-grace-1.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0581-question.md: Routine Q&A and job runs. The 2 AM nightly job move is still only a proposal, already tracked in proposal.nightly_job_time.
- 0582-planning.md: Routine planning. The 2 AM nightly job move is still undecided. No lasting fact.
- 0583-one-off.md: One-off requests that change no rule. Rounding, currency, priority accounts and fiscal year rules are unchanged.
- 0584-standup.md: Routine standup. The region answer matches the existing region_basis rule.
- 0585-one-off.md: One-off requests and Q&A that change no rule.
- 0586-standup.md: Routine standup. No rule change.
- 0587-planning.md: Routine planning. The 2 AM nightly job move is still undecided.
- 0589-question.md: Routine Q&A. The answers match existing rules (top N ordering, currency, net revenue).
