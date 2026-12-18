# Changes in checkpoint v59

Risk: **review**

Rolls up 10 notes, through 0590. 10 ops. Topics touched: late_lines. checkpoint.md is about 1238 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- late_lines/late_line: was 'Late line: l_receiptdate > DATE_ADD(l_commitdate, 3), i.e. received MORE than 3 days after the commit date. On-time rate follows the same rule (on-time = NOT late). Decision 2027-09-10 (Ops); was 2 days before.' [F0035], now 'Late line: l_receiptdate > DATE_ADD(l_commitdate, 1), i.e. received MORE than 1 day after the commit date. On-time rate follows the same rule (on-time = NOT late). Decision 2028-04-07 (Ops: Ken, Raj); was 3 days before (2 days before 2027-09-10).' [F0047]. Why: Ops decided the late grace period is now 1 day. (0590-ops-late-grace-1.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0581-question.md: Routine Q&A, job runs and an undecided idea about moving the nightly job. Nothing lasting.
- 0582-planning.md: Backlog grooming, undecided nightly job idea, and a network-blip retry. No rule change.
- 0583-one-off.md: One-off requests only (3-decimal audit report, euro request, marketing list, calendar-year slip, Egypt question). Existing rules unchanged.
- 0584-standup.md: Standup chatter and a region question already answered by existing rules.
- 0585-one-off.md: One-off requests only. Priority account, rounding, currency and fiscal year rules are unchanged.
- 0586-standup.md: Standup chatter and job runs. Nothing lasting.
- 0587-planning.md: Planning chatter, undecided ideas and a network-blip retry. No decision.
- 0588-access.md: Access outcomes match the existing gold_schema_access and samples_tpch_access facts. No change.
- 0589-question.md: Routine Q&A. The currency rule is unchanged.
