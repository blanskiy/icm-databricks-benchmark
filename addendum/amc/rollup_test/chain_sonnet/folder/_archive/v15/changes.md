# Changes in checkpoint v15

Risk: **review**

Rolls up 10 notes, through 0150. 11 ops. Topics touched: late_lines, team_ops. checkpoint.md is about 942 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0033 late_lines/late_line_rule: Late line: received MORE than 2 days after the commit date. SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). On-time rate follows the same rule. (0150-ops-late-grace-2.md)

## Updated (2)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access was requested and denied (Ken on 2026-05-19, Dana on 2026-05-20, Tom on 2026-05-26, Sofia on 2026-06-03, Ana on 2026-07-01, Omar on 2026-07-02).' [F0027], now 'Analysts have read-only access to the gold schema. Write access was requested and denied (Ken on 2026-05-19, Dana on 2026-05-20, Tom on 2026-05-26, Sofia on 2026-06-03, Ana on 2026-07-01, Omar on 2026-07-02, Priya on 2026-07-28).' [F0031]. Why: Priya's write access request was denied on 2026-07-28. (0147-access.md)
- team_ops/samples_tpch_access: was 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12). Tom's request was granted on 2026-05-15, Mia's on 2026-05-19 (re-confirmed), Sofia's on 2026-05-20 (re-confirmed 2026-07-02) and Ana's on 2026-05-26 (re-confirmed). Omar's request was granted on 2026-06-17. Raj's request was granted on 2026-07-01. Lee's request was granted on 2026-07-16.' [F0030], now 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Raj have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30 (re-confirmed 2026-06-12). Tom's request was granted on 2026-05-15, Mia's on 2026-05-19 (re-confirmed), Sofia's on 2026-05-20 (re-confirmed 2026-07-02) and Ana's on 2026-05-26 (re-confirmed). Omar's request was granted on 2026-06-17. Raj's request was granted on 2026-07-01. Lee's request was granted on 2026-07-16 (re-confirmed 2026-07-28).' [F0032]. Why: Lee's access to samples.tpch was re-confirmed on 2026-07-28. (0147-access.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0141-question.md: Routine user questions and job runs; nothing new that lasts.
- 0142-question.md: Routine questions and job runs; region answer matches the existing rule region_is_customer.
- 0143-standup.md: Routine standup and job runs; no lasting facts.
- 0144-run-log.md: Routine run log. The Egypt question was answered with 'follow the nation table as it is', so no rule changed.
- 0145-standup.md: Routine standup and job runs; no lasting facts.
- 0146-run-log.md: Routine run log with passing data quality checks; nothing lasting.
- 0148-run-log.md: Routine run log; moving the nightly job to 2 AM is only an idea to discuss, not a decision.
- 0149-run-log.md: Routine run log and a dashboard question already explained; nothing lasting.
