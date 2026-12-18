# Changes in checkpoint v50

Risk: **review**

Rolls up 10 files, through 0500. checkpoint.md is about 1525 of 2000 tokens.

## Added (1)
- F312: Money amounts are rounded to whole dollars (0 decimals), a finance decision dated 2027-12-03. Rates are not affected. The earlier 3-decimal audit-sample reports were one-time exceptions and did not change the rule at the time. (0500-finance-whole-dollars.md)

## Changed (0)
- none

## Superseded (1)
- F015: The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (requested again, latest 2027-11-15, still no rule change). Replaced by F312. Why: Finance decided on 2027-12-03 that money amounts are rounded to whole dollars, so 'normal rounding rule unchanged' no longer holds. The 3-decimal exception is recorded in F312.

## Dropped (9)
- F313: Planning note 2027-11-22: backlog grooming, a possible move of the nightly job, and a job-run table. A marketing list of customers with a balance over 9,000 was a one-off and does not change the priority account rule.. Why: routine, no lasting effect
- F314: Ad hoc requests 2027-11-23: euro request, 4,000 balance list, 3-decimal audit report, Egypt question and SHIP express question. All were reconfirmations with no rule change.. Why: routine, no lasting effect
- F315: Standup 2027-11-24: laptop policy, demo date, and a slide that used calendar year instead of fiscal year was fixed with no rule change.. Why: routine, no lasting effect
- F316: Standup 2027-11-25: cover for Friday, dashboard layout, and the Egypt question answered by following the nation table.. Why: routine, no lasting effect
- F317: Access requests 2027-11-26: write access to gold denied, read access to samples.tpch granted via the analysts group, service principal rotated.. Why: routine, no lasting effect
- F318: Run log 2027-11-29: nightly revenue job ran without errors, a test query timed out, and read access to samples.tpch was granted via the analysts group.. Why: routine, no lasting effect
- F319: Run log 2027-11-30: data quality checks passed, row counts match the source, and a test query timed out.. Why: routine, no lasting effect
- F320: Standup 2027-12-01: query owner tagging reminder, dashboard layout, and the Egypt question answered by following the nation table.. Why: routine, no lasting effect
- F321: Run log 2027-12-02: nightly revenue job ran without errors, data quality passed, an orders extract retry succeeded, and a data dictionary page was proposed.. Why: routine, no lasting effect
