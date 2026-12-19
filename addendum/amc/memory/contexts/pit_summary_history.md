# Memory summary with rule history (notes 0001-0200)

# Project memory summary

Last note processed: 0200-run-log.md (2026-10-09). Notes 0191 to 0200 (2026-09-28 to 2026-10-09): one rule change, the late line grace period goes from 2 to 3 days (0192, 2026-09-29). No new proposals. Earlier periods:
- 0181 to 0190 (2026-09-14 to 09-25): one rule change, the rounding rule (0185, 2026-09-18).
- 0171 to 0180 (2026-08-31 to 09-11): none.
- 0161 to 0170 (2026-08-17 to 08-28): two rule changes. Net revenue reverts to excluding returned lines (0163, 2026-08-19). The priority account rule changes (0170, 2026-08-28).
- 0151 to 0160 (2026-08-03 to 08-14): none.
- 0141 to 0150 (2026-07-20 to 07-31): 0150 (2026-07-31) approves the 1 July fiscal year start proposed in 0140.
- 0131 to 0140 (2026-07-06 to 07-17): one new proposal, the 1 July fiscal year start (0140).
- 0121 to 0130 (2026-06-22 to 07-03): one rule change, the late line grace period (0125).
- 0111 to 0120: none.
- 0101 to 0110 (2026-05-25 to 06-05): one rule change, the express shipping definition (0110).
- 0091 to 0100: 0097 (2026-05-19) rejects the 1 January fiscal year proposal from 0088.
- 0081 to 0090: only that proposal, undecided.
- 0071 to 0080: one rule change, the region grouping (0078).
- 0061 to 0070: one rule change, the priority account threshold (0063).
- 0051 to 0060: none.

## Business rules and their history

Values are listed oldest first. Each entry gives the effective date and the source note. "IN FORCE" marks the current value.

### Rounding rule (money and rates)
- Before 2026-09-18: the normal rounding rule is not stated in the notes. One-time 3-decimal audit reports (many dates from 2026-01-05, latest 0178 on 2026-09-09) did NOT change it.
- **2026-09-18 (note 0185, finance whole dollars; Dana, Raj): money amounts are rounded to whole dollars (0 decimals) in every answer. Rates keep 4 decimals. IN FORCE.**
- Summary by period: up to 2026-09-17, not stated. From 2026-09-18, money to 0 decimals, rates to 4 decimals.
- 0196 (2026-10-05): finance asked for a one-time 3-decimal report for an audit sample. The note says the normal rounding rule does not change. So one-time audit reports do not change the whole-dollar rule, even after 2026-09-18.
- The notes do not say whether the 2026-09-18 change is retroactive.

### Fiscal year start
- Before 2026-01-20: the fiscal year started on 1 February (the "February rule" in metrics.md). The effective date of that value is not given.
- 2026-01-20 (note 0012, finance sync): the fiscal year starts on 1 April. FY1995 ran from 1994-04-01 to 1995-03-31. This replaced the February rule. The note says "from today". Calendar-year questions did not change.
- **2026-07-31 (note 0150, board approves july; Dana, Raj): the fiscal year starts on 1 July. IN FORCE.** FY1995 runs from 1994-07-01 to 1995-06-30. This replaces the 1 April rule. The note says "From today".
- Summary by period: up to 2026-01-19, 1 February. From 2026-01-20 to 2026-07-30, 1 April. From 2026-07-31, 1 July.
- The notes do not say whether any of these changes is retroactive. Questions dated before 2026-07-31 use the 1 April start (from 2026-01-20) or the 1 February start (earlier).
- Proposal, REJECTED (note 0088, 2026-05-06; Dana, Omar): move the start to 1 January to match the parent company. It was undecided from 2026-05-06 to 2026-05-18. On 2026-05-19 (note 0097; Dana, Omar, Raj) it was rejected because the audit cost is too high. It was never in force.
- Proposal, APPROVED (note 0140, 2026-07-17; Dana, Omar): start the fiscal year on 1 July after the merger, pending board approval. It was pending from 2026-07-17 to 2026-07-30; reports were not to change in that time. The board approved it in note 0150, effective 2026-07-31.

### Late line / on-time rate definition
- Before 2026-06-26: any receipt after the commit date counted as late (inferred from note 0125, "Before, any day after commit was late", i.e. `l_receiptdate > l_commitdate`). The date it began is not given.
- 2026-06-26 (note 0125, ops late grace; Ken (operations), Raj): a line is late only if it is received MORE than 2 days after the commit date. SQL: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. The on-time rate follows the same rule.
- **2026-09-29 (note 0192, ops late grace 3; Ken, Raj): the grace period is now 3 days, not 2. A line is late only if received MORE than 3 days after the commit date. IN FORCE.** SQL: `l_receiptdate > DATE_ADD(l_commitdate, 3)`. The on-time rate follows the same rule.
- Summary by period: up to 2026-06-25, 0 days grace. From 2026-06-26 to 2026-09-28, more than 2 days. From 2026-09-29, more than 3 days.
- The notes do not say whether the changes are retroactive.

### Express shipping definition
- Before 2026-02-03: express was ship mode AIR and REG AIR (inferred from note 0022, "next to AIR and REG AIR"). The date it began is not given. Standard shipping was everything else.
- 2026-02-03 (note 0022, sales ops express; Mia, Raj): ship mode FOB counted as express, next to AIR and REG AIR. Reason: FOB lines go by the premium carrier since the new contract.
- 2026-03-10 (note 0047, sales ops express revert; Mia, Raj): the FOB change was reverted because the carrier contract fell through. Express was AIR and REG AIR only. FOB was standard again.
- **2026-06-05 (note 0110, sales ops express air only; Mia, Raj): express shipping is now AIR only. IN FORCE.** REG AIR moves to standard because it now runs on the regular schedule. Standard is everything else (REG AIR, FOB and all other modes except AIR). The note says "Old express reports will be restated", so express reports from before 2026-06-05 are to be restated to the AIR-only definition. It gives no date range and does not say whether other old queries change.
- Summary by period: up to 2026-02-02, AIR and REG AIR. From 2026-02-03 to 2026-03-09, AIR, REG AIR and FOB. From 2026-03-10 to 2026-06-04, AIR and REG AIR. From 2026-06-05, AIR only.
- The notes do not say whether 0022 and 0047 are retroactive.
- SHIP as express was requested many times (first 2026-01-12, latest 2026-10-06 in 0197). It was never approved, and SHIP is not express.

### Region groups (EMEA / Africa)
- Before 2026-04-22: three region groups, EMEA, Americas and APAC. EMEA included EUROPE, MIDDLE EAST and AFRICA (inferred from note 0078, "AFRICA leaves EMEA", "now show four groups"). The date it began is not given.
- **2026-04-22 (note 0078, regional review emea; Sofia (regional sales), Dana, Raj): AFRICA leaves EMEA and becomes its own region group, named Africa. IN FORCE.** EMEA is now EUROPE and MIDDLE EAST only. Americas and APAC do not change. Reports that list region groups show four groups: EMEA, Americas, APAC, Africa.
- Summary by period: up to 2026-04-21, EMEA = EUROPE + MIDDLE EAST + AFRICA (three groups). From 2026-04-22, EMEA = EUROPE + MIDDLE EAST, with Africa separate (four groups).
- The notes do not say whether the change is retroactive.
- This is separate from the rule that region means the customer's region (see below), which did not change.
- The Egypt question (see requests) is still answered by following the nation table.

### Priority account rule
- Before 2026-04-01: priority accounts needed an account balance over 5,000 (inferred from note 0063, "was 5,000"). The date it began is not given. The segments were BUILDING and MACHINERY.
- 2026-04-01 (note 0063, account mgmt priority; Lee (account management), Raj): priority accounts need an account balance over 7,000. Segments stayed BUILDING and MACHINERY.
- **2026-08-28 (note 0170, account mgmt priority auto; Lee, Raj): priority accounts are customers with an account balance over 8,000 in segment BUILDING, MACHINERY or AUTOMOBILE. IN FORCE.** It replaces the 7,000 rule. AUTOMOBILE is a new segment.
- Summary by period: up to 2026-03-31, over 5,000 (BUILDING, MACHINERY). From 2026-04-01 to 2026-08-27, over 7,000 (BUILDING, MACHINERY). From 2026-08-28, over 8,000 (BUILDING, MACHINERY, AUTOMOBILE).
- The notes do not say whether the changes are retroactive.
- One-off marketing lists by balance were explicitly said NOT to change this rule (see one-off requests).

### Net revenue definition
- Before 2026-02-25: net revenue EXCLUDED returned lines (filtered out `l_returnflag = 'R'`). This is inferred from note 0038, which says the metric "no longer filters" them out. The date it began is not given. It is the original definition in metrics.md.
- 2026-02-25 (note 0038, finance net revenue; Dana, Omar (controller), Raj): net revenue INCLUDED returned lines. Returns were booked as a separate reserve. The formula was `SUM(l_extendedprice * (1 - l_discount))` over all lines.
- **2026-08-19 (note 0163, finance net revenue revert; Dana, Omar, Raj): net revenue EXCLUDES returned lines again (`l_returnflag <> 'R'`). IN FORCE.** The auditors rejected the returns reserve. This reverses note 0038 and matches the original metrics.md. The formula is `SUM(l_extendedprice * (1 - l_discount))` over lines that are not returned.
- Gross revenue did not change.
- Summary by period: up to 2026-02-24, returned lines excluded. From 2026-02-25 to 2026-08-18, returned lines included. From 2026-08-19, returned lines excluded.
- The notes do not say whether the changes are retroactive.
- Gross margin follows net revenue (see below). It was not net of returns from 2026-02-25 to 2026-08-18, and is net of returns again from 2026-08-19.

### Rules referred to, with no change in the notes
- **Region = customer's region**, not the supplier's, per rules.md. Confirmed many times (latest 0183 on 2026-09-16). It is not changed by the region group change.
- **Gross margin**: it follows net revenue (metrics.md; latest confirmed 0183 on 2026-09-16). Which net revenue definition applies depends on the date (see above).
- **AOV**: defined in metrics.md. The definition is not restated in the notes (latest question 0184 on 2026-09-17).
- **Currency**: there is no conversion. Answer in dollars (confirmed many times, latest 0197 on 2026-10-06).
- **Fiscal year vs calendar year**: slides that used calendar year where fiscal year was meant were fixed. No rule change (latest 0197 on 2026-10-06).
- **Nation/region mapping**: follow the nation table as it is. Egypt is not reassigned (latest 0199 on 2026-10-08).
- **Top-N display**: top 10 nations are allowed. Order by the metric, ties by key (0020, 2026-01-30; confirmed many times, latest 0183 on 2026-09-16).

## Proposals and requests

The fiscal year proposals and the SHIP-as-express thread were requests to change a rule. The 1 January proposal was rejected, the 1 July proposal was approved, and SHIP was never approved. (The express rule did change in 0110, but not to add SHIP.) The Egypt and write-access requests did not change anything either.

| Request | Dates (notes) | Outcome |
| --- | --- | --- |
| Finance: fiscal year start on 1 July after the merger | proposed 2026-07-17 (0140); approved by the board 2026-07-31 (0150) | APPROVED. Fiscal year starts 1 July from 2026-07-31. |
| Finance (Omar): move fiscal year start to 1 January | proposed 2026-05-06 (0088); rejected 2026-05-19 (0097) | REJECTED (audit cost too high). |
| Sales: can SHIP count as express? | repeated about 18 times from 2026-01-12 (0006) to 2026-06-03 (0108); again 06-23, 07-09, 07-20, 07-21, 08-04, 08-06, 08-07, 08-17, 08-20, 09-09, 09-14, 09-28 (0191), 09-30 (0193), 10-01 (0194), 10-05 (0196), 10-06 (0197) | No decision. Not approved. Keep the current rule. |
| Regional team: does Egypt belong to MIDDLE EAST or AFRICA? | repeated about 18 times from 2026-01-12 (0006) to 2026-06-03 (0108); again 06-23, 06-29, 07-20, 07-22, 08-07, 08-17, 08-20, 09-08, 09-09, 09-14, 10-01 (0194), 10-06 (0197), 10-08 (0199) | Not changed. Follow the nation table. |
| Write access to the gold schema | about 21 requests from Priya 2026-01-14 (0008) to Sofia 06-12 (0115); then Sofia 06-25, Ken 07-01, Priya 07-03, Sofia 07-06, Ana 07-16, Raj 07-24, Priya 07-30, Dana 08-04, Omar 08-13, Priya 10-07 (0198), Lee 10-08 (0199) | Denied every time. Analysts are read-only. |

Ideas and possible changes that are not decisions:
- Moving the nightly job to 2 AM: "may move, to be discussed" (many notes, latest 0200 on 2026-10-09). Not decided.
- Reviewing the alerting thresholds next month (many notes, latest 0193 on 2026-09-30). Not a rule.
- A forecast view next quarter has no dates (latest 0190 on 2026-09-25).
- A data dictionary page is an idea (latest 0193: Ana to draft). No rule is involved.

## One-off requests (not rule changes)

- Customer lists by balance for marketing campaigns: over 9,000 (2026-01-05, 02-23, 03-31, 08-06, 10-01), over 6,000 (2026-01-12, 02-05, 02-26, 05-01, 05-29, 06-23, 07-02, 08-07, 09-08, 09-14, 10-05), over 4,000 (2026-01-26, 03-06, 04-09, 04-16, 05-25, 06-18, 06-29, 07-22) and over 6,500 (2026-03-25, 09-28). None of them changed the priority account rule.
- Finance reports with 3 decimals for audit samples (many dates from 2026-01-05, latest 2026-10-05 (0196)). They never change the normal rounding rule, including the whole-dollar rule of 2026-09-18.
- Revenue in euros requested by a partner (many dates from February, latest 2026-10-06 (0197); also 09-28, 10-05). Declined. Answer in dollars.

## Other facts that may matter

- The analysts group has read access to samples.tpch. Many grants through the group (latest: Priya 2026-10-08, Ken 2026-10-07, Tom 2026-10-02).
- Analysts have read-only access to the gold schema (see the write-access requests above).
- The two dashboards differed because one used ship date and the other order date (explained many times, latest 0186 on 2026-09-21). It is not a rule change.
- The daily DBU limit is mentioned in the notes, but its value is not stated (0200 on 2026-10-09: about 21 DBU that day, within the limit).
- Data quality checks passed on many dates (latest 0195 on 2026-10-02). Row counts matched the source (latest 0200 on 2026-10-09).
- The service principal for the dashboard was rotated many times, the latest 2026-10-08 (0199). The old secret was disabled each time.
- Audit log reviews found no unusual access (latest 0198 on 2026-10-07).
