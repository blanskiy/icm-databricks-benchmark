# Changes in checkpoint v55

Risk: **review**

Rolls up 10 notes, through 0550. 9 ops. Topics touched: team_ops. checkpoint.md is about 1558 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Mia 2028-01-17; Ana 2028-01-21; Sofia 2028-01-11; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0094], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Tom 2028-02-11; Dana 2028-02-02; Mia 2028-01-17; Ana 2028-01-21; Sofia 2028-01-11; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0099]. Why: New read grants for Dana (2028-02-02) and Tom (2028-02-08, again 2028-02-11) through the analysts group. (0543-planning.md, 0547-access.md, 0550-planning.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2028-01-21 (previous: 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0096], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-02-08 (previous: 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0100]. Why: Service principal rotated 2028-02-08; old secret disabled. (0547-access.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0541-run-log.md: Retries, DBU cost and timeouts only. The 3-decimal one-off audit report and unchanged normal rounding are already recorded (one_off_3_decimals).
- 0542-run-log.md: Run log only: timeout, auto-stop after 3 min idle (observed, config unchanged), DBU cost. No lasting rule.
- 0544-question.md: Q&A that restates existing rules (top-N ties, gross margin follows net revenue). AOV definition lives in metrics.md, not in this note.
- 0545-planning.md: Alerting review, backlog and dictionary page are routine. Egypt rule reconfirmed (already in egypt key, no change).
- 0546-run-log.md: Run log only: nightly job duration, retries, timeout. No rule change.
- 0548-question.md: Q&A restating existing rules: ship vs order date basis (date_basis), customer region (region_basis), gross margin follows net revenue.
- 0549-run-log.md: DQ checks passed, row counts matched. Auto-stop of 20 min was observed idle time; configured auto_stop stays 40 min.
