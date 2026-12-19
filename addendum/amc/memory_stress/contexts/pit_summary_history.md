# Memory summary with rule history (notes 0001-0600)

# summary.md

Notes covered: 0001 to 0600 (2026-01-05 to 2028-04-21). Notes that set or change a business rule: 0020 (large order), 0025 (bulk line), 0030 (fiscal year start), 0035 (discounted line), 0045 (express, FOB added), 0050 (core markets), 0060 (net revenue), 0070 (express, FOB reverted), 0080 (urgent order), 0090 (priority account), 0100 (small part), 0110 (premium brands), 0120 (EMEA / Africa), 0130 (VIP customer), 0150 (late line), 0180 (large order), 0200 (core markets), 0250 (express, AIR only), 0260 (bulk line), 0300 (priority account), 0330 (net revenue, changed back), 0360 (small part), 0400 (fiscal year start), 0420 (large order), 0440 (late line), 0450 (core markets), 0470 (bulk line), 0480 (express, FOB added again), 0490 (premium brands, Brand#33 added), 0500 (rounding, money in whole dollars), 0540 (rounding, rates to 3 decimals), 0560 (priority account, MACHINERY removed) and 0590 (late line, grace 1 day). Note 0230 rejects the 0210 proposal and changes no rule. Note 0520 is an undecided proposal (fiscal year start 1 October) and changes no rule. Notes 0581 to 0589 and 0591 to 0600 change no rule. All other notes restate rules, turn down requests, or are logs. The full text of rules.md and metrics.md is not in these notes, so any value not written below is unknown. Do not guess it.

## Rules and their history

Each entry lists the value, the date it took effect (or was first seen) and the source note, oldest first. "First seen" is not an effective date. The notes usually do not say whether a change is applied to earlier periods.

**Large order**
- Before 2026-01-30: unknown.
- 2026-01-30 (0020, Mia): o_totalprice over 300,000.
- 2026-07-17 (0140): Tom claimed 500,000. Wrong. The rule stayed 300,000.
- 2026-09-11 (0180, Mia and Raj): over 350,000 (was 300,000).
- 2027-08-13 (0420, Mia and Raj): over 250,000 (was 350,000). **In force now.**
- 2028-03-17 (0575): a report said 300,000. That number is old. The rule is unchanged (250,000).
- By period: 2026-01-30 to 2026-09-10, over 300,000. 2026-09-11 to 2027-08-12, over 350,000. From 2027-08-13, over 250,000.

**Late line**
- Before 2026-07-31: unknown.
- 2026-07-31 (0150, Ken and Raj): late only if received MORE than 2 days after the commit date: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. The on-time rate follows the same rule.
- 2027-09-10 (0440, Ken and Raj): grace period 3 days: `DATE_ADD(l_commitdate, 3)` (was 2).
- 2028-04-07 (0590, Ken and Raj): decision, grace period is now 1 day: `l_receiptdate > DATE_ADD(l_commitdate, 1)` (was 3). The note does not mention the on-time rate (presumably it follows the late rule, inferred from 0150). Restating earlier periods is not mentioned. **In force now.**
- By period: before 2026-07-31, unknown. 2026-07-31 to 2027-09-09, 2 days. 2027-09-10 to 2028-04-06, 3 days. From 2028-04-07, 1 day.

**Priority account**
- Before 2026-05-08: balance over 5,000, segments BUILDING and MACHINERY (the 5,000 is "was" in 0090, the segments are inferred from "segments stay"). Start date not in these notes.
- 2026-05-08 (0090, Lee and Raj): balance over 7,000 (was 5,000). Segments stay BUILDING and MACHINERY.
- 2027-02-26 (0300, Lee and Raj): balance over 8,000 (was 7,000), segment BUILDING, MACHINERY or AUTOMOBILE (AUTOMOBILE is new).
- 2028-02-25 (0560, Lee and Raj): MACHINERY leaves. Balance over 8,000 (unchanged), segment BUILDING or AUTOMOBILE. **In force now.**
- By period: before 2026-05-08, over 5,000 (BUILDING, MACHINERY). 2026-05-08 to 2027-02-25, over 7,000 (BUILDING, MACHINERY). 2027-02-26 to 2028-02-24, over 8,000 (BUILDING, MACHINERY, AUTOMOBILE). From 2028-02-25, over 8,000 (BUILDING, AUTOMOBILE).
- One-off Marketing lists by balance do **not** change this rule. Thresholds seen: over 4,000 (last 0598, 2028-04-19), 6,000 (last 0552), 6,500 (last 0554), 9,000 (last 0491).

**VIP customer**
- Before 2026-07-03: unknown.
- 2026-07-03 (0130, Lee and Raj): segment HOUSEHOLD with account balance over 9,000. Stable, no change planned. **In force now.**
- The "over 9,000" Marketing lists and the 2027-06-18 (0380) HOUSEHOLD list over 6,000 were one-offs, not VIP rule changes.

**Net revenue**
- Before 2026-03-27: the definition is not written out. Gross margin was "net of returns", so net revenue excluded returned lines (inferred). Formula in metrics.md.
- 2026-03-27 (0060, Dana and Omar): net revenue INCLUDES returned lines. SUM(l_extendedprice * (1 - l_discount)) over all lines.
- 2027-04-09 (0330, Dana, Omar and Raj): net revenue EXCLUDES returned lines again (l_returnflag <> 'R'). Reverses 0060. The note gives only the filter. The expression is presumably still l_extendedprice * (1 - l_discount) (inferred, check metrics.md). **In force now.**
- By period: before 2026-03-27, excludes returns (inferred). 2026-03-27 to 2027-04-08, includes returns. From 2027-04-09, excludes returns.

**Fiscal year start**
- Before 2026-02-13: 1 February (the "February rule in metrics.md", 0030). Start date unknown.
- 2026-02-13 (0030, Dana): 1 April. FY1995 runs 1994-04-01 to 1995-03-31.
- 2026-10-23 (0210): proposal for 1 January. **Rejected** 2026-11-20 (0230). It stayed 1 April.
- 2027-07-16 (0400, Dana and Raj): the board approved a 1 July start. FY1995 runs 1994-07-01 to 1995-06-30. **In force now.**
- 2027-12-31 (0520): proposal for 1 October next year. **Not decided.** The 1 July rule stays.
- By period: before 2026-02-13, 1 February. 2026-02-13 to 2027-07-15, 1 April. From 2027-07-16, 1 July.
- Slides using calendar year instead of fiscal year were fixed many times (last 0595, 2028-04-14). Not a rule change.

**EMEA region group**
- Before 2026-06-19: not defined in full. 0120 implies EMEA included AFRICA (inferred).
- 2026-06-19 (0120, Sofia and Dana): AFRICA leaves EMEA and becomes its own group, Africa. EMEA is EUROPE and MIDDLE EAST only. **In force now.**

**Bulk line**
- Before 2026-02-06: unknown.
- 2026-02-06 (0025, Ken): l_quantity >= 45.
- 2026-08-21 (0165): proposal for 30. Not adopted.
- 2027-01-01 (0260, Ken and Raj): >= 40 (was 45).
- 2027-10-22 (0470, Ken and Raj): >= 48 (was 40). **In force now.**
- By period: 2026-02-06 to 2026-12-31, >= 45. 2027-01-01 to 2027-10-21, >= 40. From 2027-10-22, >= 48.

**Discounted line**
- Before 2026-02-20: unknown.
- 2026-02-20 (0035, Priya): l_discount >= 0.08, stated as final. **In force now.**
- 2027-01-22 (0275): a dashboard used 0.05. That was a bug, now fixed. The rule is still 0.08.

**Urgent order**
- 2026-04-24 (0080, Tom): o_orderpriority = '1-URGENT' only. Before that, unknown. **In force now.**
- 2027-04-30 (0345): '2-HIGH' does not count as urgent. Rule unchanged.

**Small part**
- Before 2026-05-22: unknown.
- 2026-05-22 (0100, Ana and Raj): p_size <= 10.
- 2027-05-21 (0360, Ana and Raj): p_size <= 5 (was 10). **In force now.**

**Premium brands**
- Before 2026-06-05: unknown.
- 2026-06-05 (0110, Ana and Raj): Brand#11 and Brand#22.
- 2027-11-19 (0490, Ana and Raj): Brand#33 added. **In force now.**
- Now: Brand#11, Brand#22, Brand#33.

**Express classification**
- Before 2026-03-06: AIR and REG AIR (inferred from 0045). SHIP and FOB were not express.
- 2026-03-06 (0045, Mia and Raj): FOB added. Express is AIR, REG AIR, FOB.
- 2026-04-10 (0070, Mia and Raj): FOB reverted. Express is AIR and REG AIR.
- 2026-12-18 (0250, Mia and Raj): AIR only. REG AIR moves to standard.
- 2027-11-05 (0480, Mia and Raj): FOB counts as express again, with the new carrier. Express is AIR and FOB. REG AIR stays standard. **In force now.**
- By period: before 2026-03-06, AIR and REG AIR. 2026-03-06 to 2026-04-09, AIR, REG AIR, FOB. 2026-04-10 to 2026-12-17, AIR and REG AIR. 2026-12-18 to 2027-11-04, AIR only. From 2027-11-05, AIR and FOB.
- Not approved: Sales proposed SHIP as express on 2026-01-14 (0008). No decision. Asked many times, most recently 2028-04-20 (0599): "Keep the current rule". SHIP is not express.

**Core markets** (by the customer's nation)
- Before 2026-03-13: unknown.
- 2026-03-13 (0050, Sofia): UNITED STATES, GERMANY, JAPAN.
- 2026-10-02 (0195): Marketing used INDIA too, as a one-off. Not a rule change.
- 2026-10-09 (0200, Sofia and Raj): CHINA joins. UNITED STATES, GERMANY, JAPAN, CHINA.
- 2027-09-24 (0450, Sofia and Raj): JAPAN leaves. UNITED STATES, GERMANY, CHINA. **In force now.**

**Region of an order or customer**
- The customer's region, not the supplier's. First seen 2026-01-05 (0001), "per rules.md". Repeated through 2028-04-12 (0593). **In force now.**
- Egypt is not reassigned between MIDDLE EAST and AFRICA. We follow the nation table. First seen 2026-01-14 (0008), last 2028-04-19 (0598). **In force now.**

**Rounding**
- Money amounts:
  - Before 2027-12-03: the normal rule is not written in these notes (unknown).
  - 2027-12-03 (0500, Dana and Raj): whole dollars (0 decimals). **In force now.**
- Rates (on-time rate, return rate, shares):
  - Before 2028-01-28: 4 decimals (inferred from "3 decimals, not 4" in 0540). Rates were not affected by 0500.
  - 2028-01-28 (0540, Dana and Ken): 3 decimals, not 4. **In force now.**
- Restating earlier periods is not mentioned for either rule.
- One-time 3-decimal Finance audit-sample reports are one-offs, not a rule change (last 0595, 2028-04-14).

**Gross margin**
- Follows net revenue (metrics.md). Formula not in these notes. Last answered 2028-04-06 (0589).
- Until 2026-03-26 described as net of returns. Presumably it included returned lines from 2026-03-27 (0060) and excludes them again from 2027-04-09 (0330), since it follows net revenue (inference, confirm in metrics.md).

**AOV**
- Defined in metrics.md. The definition is not in these notes. Last answered 2028-04-19 (0598).

**Other standing rules**
- Top-N nation lists: top 10 allowed. Order by the metric, ties broken by key. First seen 2026-01-05 (0001), last 2028-04-12 (0593).
- Dashboards: ship date and order date give different numbers. Explained through 2028-04-18 (0597). No rule change.
- Currency: no conversion, answer in dollars. First seen 2026-01-14 (0008). Euro requests refused many times, last 0600 (2028-04-21).
- Access: analysts have read-only access to the gold schema. Write requests denied many times from 2026-01-06 (0002), last 2028-04-13 (0594). Read access to samples.tpch is granted through the analysts group (last 0594). **In force now.**

## Proposals and open items

- SHIP as express: Sales, 2026-01-14. **Not approved.** No decision through 0599.
- FOB as express: approved 2026-03-06 (0045), **reverted** 2026-04-10 (0070), **approved again** 2027-11-05 (0480).
- REG AIR removed from express: **approved** 2026-12-18 (0250).
- Fiscal year start 1 January: proposed 2026-10-23 (0210), **rejected** 2026-11-20 (0230).
- Fiscal year start 1 July: **approved** by the board 2027-07-16 (0400).
- Fiscal year start 1 October (next year): proposed 2027-12-31 (0520). **Not decided.**
- Bulk line of 30: proposed 2026-08-21 (0165), **not adopted**. Decided 40 (0260), then 48 (0470).
- Net revenue including returns (0060) was a decision, later **reversed** by decision 0330.
- Decisions, not proposals: small part <= 5 (0360), large order over 250,000 (0420), late grace 3 days (0440), late grace 1 day (0590, 2028-04-07), core markets without JAPAN (0450), bulk line 48 (0470), express AIR and FOB (0480), Brand#33 (0490), money to whole dollars (0500), rates to 3 decimals (0540), priority account without MACHINERY (0560).
- Not proposals or decisions (wrong claim, outdated figure, bug, one-offs): large order 500,000 (0140), the old 300,000 report (0575), discounted line 0.05 (0275), core markets with INDIA (0195), the HOUSEHOLD list over 6,000 (0380), balance-over-4,000 lists (0561, 0576, 0578, 0583, 0585, 0598), 3-decimal audit reports (last 0595).
- Open and undecided:
  - A forecast view next quarter (no dates, last 0593, 2028-04-12).
  - A data dictionary page. The owner is not settled: many people were named over time. The latest is Raj, "will draft", 0596 (2028-04-17). Earlier: Omar (0587), Priya (0574), Mia (0563), Raj (0555), Tom (0550), Dana (0543), Raj (0545).
  - A review of alerting thresholds "next month" (not done, last 0587, 2028-04-04).
  - Moving the nightly job to 2 AM ("to be discussed", last 0596, 2028-04-17).

## Left out as not relevant to rules

Job run tables and logs, timeouts, retries, DBU costs, warehouse auto-stop, service principal rotation, audit log reviews, data quality and row-count checks, standups, demo scheduling, staffing and absences, dashboard layout, backlog grooming, query tagging reminders, SQL style guide pairing, laptop policy and standup length.
