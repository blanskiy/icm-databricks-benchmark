# Changes in checkpoint v17

Risk: **review**

Rolls up 10 files, through 0170. checkpoint.md is about 1134 of 3000 tokens.

## Added (3)
- F082: Net revenue EXCLUDES returned lines again (finance decision 2026-08-19, Dana/Omar/Raj): the auditors rejected the returns reserve. Net revenue is SUM(l_extendedprice * (1 - l_discount)) over lines with l_returnflag <> 'R', as in the original metrics.md. This reverses the 2026-02-25 change (note 0038), under which net revenue included returned lines from 2026-02-25 to 2026-08-18. Gross revenue does not change. (0163-finance-net-revenue-revert.md)
- F083: Gross margin follows net revenue (per metrics.md). Since the 2026-08-19 finance decision net revenue excludes returned lines again, so gross margin is net of returns again. Between 2026-02-25 and 2026-08-18 net revenue included returned lines, so margin was not net of returns in that period. Asked again 2026-08-20 (Lee) and 2026-08-26 (Dana); answer is to follow net revenue per metrics.md. (0163-finance-net-revenue-revert.md, 0164-one-off.md, 0168-run-log.md)
- F084: Priority accounts: account balance over 8,000 and segment BUILDING, MACHINERY or AUTOMOBILE (account management decision 2026-08-28, Lee/Raj). This replaces the 7,000 rule (in force from 2026-04-01; it was 5,000 before) and adds AUTOMOBILE to the segments. One-off marketing lists of customers by balance (e.g. over 9,000, over 6,500, over 6,000, over 4,000) do not change the rule. (0170-account-mgmt-priority-auto.md)

## Changed (0)
- none

## Superseded (3)
- F003: Priority accounts need an account balance over 7,000 (account management decision 2026-04-01, Lee/Raj; the threshold was 5,000 before). Segments stay BUILDING and MACHINERY. One-off marketing lists of customers by balance (over 9,000, over 6,500, over 6,000 and over 4,000, repeated from 2026-01-05 through 2026-07-02, then over 9,000 on 2026-08-06 and over 6,000 on 2026-08-07) do not change the rule. Replaced by F084. Why: Account management decision 2026-08-28 raised the threshold to 8,000 and added AUTOMOBILE segment.
- F005: Gross margin follows net revenue (per metrics.md). Until 2026-02-25 net revenue excluded returned lines, so margin was net of returns. Since the 2026-02-25 finance decision, net revenue includes returned lines, so gross margin is no longer net of returns. Asked again from 2026-03-24 through 2026-06-24, and on 2026-08-05, 2026-08-11 and 2026-08-14; answer is to follow net revenue per metrics.md. Replaced by F083. Why: Net revenue reverted to excluding returned lines on 2026-08-19, so the gross margin statement changed.
- F031: Net revenue now INCLUDES returned lines (finance decision 2026-02-25, Dana/Omar/Raj). Returns are booked as a separate reserve, so the net revenue metric no longer filters out l_returnflag = 'R'. Net revenue is still SUM(l_extendedprice * (1 - l_discount)), now over all lines. Gross revenue does not change. Replaced by F082. Why: Finance decision 2026-08-19 reverted the 2026-02-25 change; net revenue excludes returned lines again.

## Dropped (6)
- F085: Ad hoc requests 2026-08-17 (SHIP express, Egypt, calendar vs fiscal slide, 3-decimal audit report, euros, forecast view): all repeats, no decisions.. Why: routine, no lasting effect
- F086: Run log 2026-08-18: job costs, row counts, data quality check, possible 2 AM nightly job move to be discussed.. Why: routine, no lasting effect
- F087: Planning 2026-08-21: backlog grooming, repeated undecided ideas, dashboard difference explained again.. Why: routine, no lasting effect
- F088: Standup 2026-08-24: SQL style guide pairing, standups 15 minutes, demo moved, service principal rotated.. Why: routine, no lasting effect
- F089: Run log 2026-08-25: warehouse auto-stop, nightly job ran, dashboard difference explained again.. Why: routine, no lasting effect
- F090: Standup 2026-08-27: standups 15 minutes, demo moved, coverage, data quality passed.. Why: routine, no lasting effect
