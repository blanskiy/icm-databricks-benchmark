# Changes in checkpoint v15

Risk: **review**

Rolls up 10 files, through 0150. checkpoint.md is about 927 of 2000 tokens.

## Added (1)
- F118: A line is late only if received MORE than 2 days after the commit date (grace of 2 days), decided by ops on 2026-07-31. SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). The on-time rate follows the same rule. (0150-ops-late-grace-2.md)

## Changed (2)
- F005: was 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-07-02). Read access to samples.tpch is granted through the analysts group (latest 2026-07-16).', now 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-07-28). Read access to samples.tpch is granted through the analysts group (latest 2026-07-28).' (0002-access.md, 0074-access.md, 0079-access.md, 0102-access.md, 0108-standup.md, 0115-access.md, 0118-one-off.md, 0121-question.md, 0128-access.md, 0129-access.md, 0139-access.md, 0147-access.md)
- F012: was 'Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). Reconfirmed when the regional team asked again, latest on 2026-07-15.', now 'Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). Reconfirmed when the regional team asked again, latest on 2026-07-23.' (0008-one-off.md, 0009-one-off.md, 0043-planning.md, 0065-one-off.md, 0107-one-off.md, 0109-one-off.md, 0118-one-off.md, 0138-one-off.md, 0144-run-log.md)

## Superseded (0)
- none

## Dropped (7)
- F111: 2026-07-20 user questions (dashboard date basis, AOV, gross margin follows net revenue) only repeated existing rules; job run table only.. Why: routine, no lasting effect
- F112: 2026-07-21 user questions (top 10 nations, gross margin, dashboards, customer region, AOV) only repeated existing rules; job run table only.. Why: routine, no lasting effect
- F113: 2026-07-22 standup: laptop policy sent to IT, dashboard layout work, job runs.. Why: routine, no lasting effect
- F114: 2026-07-24 standup: dashboard layout work, demo moved, nightly job run, job runs.. Why: routine, no lasting effect
- F115: 2026-07-27 run log: job cost, test query timeout, data quality passed, job runs.. Why: routine, no lasting effect
- F116: 2026-07-29 run log: query timeout, nightly job, data quality passed, possible 2 AM move only to be discussed.. Why: routine, no lasting effect
- F117: 2026-07-30 run log: test query timeout, warehouse auto-stop, retry, dashboard date basis question explained.. Why: routine, no lasting effect
