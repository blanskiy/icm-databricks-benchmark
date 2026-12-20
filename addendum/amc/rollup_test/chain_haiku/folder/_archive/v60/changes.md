# Changes in checkpoint v60

Risk: **review**

Rolls up 10 notes, through 0600. 11 ops. Topics touched: team_ops. checkpoint.md is about 1640 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/access.gold_schema: was 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24, Sofia 2028-03-13, Raj 2028-03-22, Priya 2028-04-05).' [F0110], now 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24, Sofia 2028-03-13, Raj 2028-03-22, Priya 2028-04-05, Lee 2028-04-10, Omar 2028-04-13).' [F0113]. Why: Two more write requests denied (Lee 2028-04-10, Omar 2028-04-13). (0591-access.md, 0594-access.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Ana 2028-04-05; Lee 2028-03-13; Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0111], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Priya 2028-04-13; Mia 2028-04-10; Ana 2028-04-05; Lee 2028-03-13; Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0114]. Why: New grants: Mia 2028-04-10 and Priya 2028-04-13. (0591-access.md, 0594-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2028-03-22 (previous: 2028-03-13, 2028-03-02, 2028-02-24, 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0109], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-04-10 (previous: 2028-03-22, 2028-03-13, 2028-03-02, 2028-02-24, 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0115]. Why: Rotation on 2028-04-10. (0591-access.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0592-standup.md: Standup logistics, laptop policy, and a euro request already covered by the currency rule.
- 0593-question.md: Region basis, date basis and top-10 rules already recorded; forecast view has no dates or rule.
- 0595-one-off.md: SHIP-as-express still undecided (keep current rule); 3-decimal audit sample is one-off; calendar-year slide fixed with no rule change; currency rule already recorded.
- 0596-planning.md: 2 AM nightly job is still under discussion (proposal.nightly_job_time stays); data dictionary idea and backlog are not rules.
- 0597-standup.md: Query tagging reminder already recorded; standup, layout and demo logistics have no lasting rule.
- 0598-one-off.md: Balance-over-4000 list is a one-off that explicitly does not change priority_accounts; Egypt rule already recorded; euro request already covered by currency rule; AOV definition is not in this note.
- 0599-run-log.md: Row-count and DQ checks passed, job timing, and a test query timeout; no rule or decision changed.
- 0600-standup.md: Coverage, pairing, laptop policy and euro request (already covered by currency rule); no lasting fact.
