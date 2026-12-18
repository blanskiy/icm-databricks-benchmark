# Checkpoint

## Metric and business rules
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed, latest 2028-01-27. [F001]
- Region groups: AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only (decided 2026-06-19). [F104]
- Net revenue EXCLUDES returned lines (finance decision, 2027-04-09, reversing the earlier include-returns change). Formula: SUM(l_extendedprice * (1 - l_discount)) over lines with l_returnflag <> 'R'. [F202]
- Gross margin follows net revenue, so it also excludes returned lines (decision of 2027-04-09); AOV and related definitions are in metrics.md. Reconfirmed, latest 2028-01-14. [F003]
- Rounding: money amounts are rounded to whole dollars (0 decimals), finance decision 2027-12-03. 3-decimal audit-sample reports (latest request 2028-01-24) were one-time exceptions, not rule changes. [F312]
- Rates (on-time rate, return rate, shares) are rounded to 3 decimals, not 4 (finance decision, 2028-01-28). Money stays at whole dollars. [F348]
- Priority accounts need a customer balance over 8,000 (was 7,000, earlier 5,000) and a segment of BUILDING or AUTOMOBILE. AUTOMOBILE was added by account management (note dated 2027-02-26). MACHINERY left the priority segments (decision 2028-02-25), so it no longer counts. [F085]
- A VIP customer is a customer in segment HOUSEHOLD with an account balance over 9,000 (accounts, 2026-07-03; stable, no change planned). Separate from the priority account rule. A HOUSEHOLD list over 6,000 (2027-06-18) was a one-off and did not change the VIP rule. [F109] [F244]
- Egypt's region follows the nation table as it is; no manual override between MIDDLE EAST and AFRICA. Reconfirmed repeatedly, latest on 2028-01-24. [F012]
- A large order is an order with o_totalprice over 250,000 (was 350,000, before that 300,000), decided by Sales on 2027-08-13. Use this for every question about large orders. A claim of 500,000 (2026-07-17) was wrong. [F026]
- An urgent order is an order with o_orderpriority '1-URGENT'; no other priority counts, e.g. '2-HIGH' does not (defined by customer service; reconfirmed 2027-04-30, unchanged). [F075]
- A bulk line is a line with l_quantity of 48 or more (was 40, before that 45), decided by ops on 2027-10-22. A proposal to lower it to 30 (2026-08-21) was not adopted. [F031] [F123]
- A discounted line is a line with l_discount of 0.08 or more (defined by pricing, final). A dashboard that used 0.05 was a bug, fixed 2027-01-22; no rule change. [F041]
- A late line is a line received MORE than 1 day after the commit date (ops decision, 2028-04-07; the grace was 3 days from 2027-09-10, and 2 days from 2026-07-31). SQL: l_receiptdate > DATE_ADD(l_commitdate, 1). The on-time rate follows the same rule. [F397]
- A small part is a part with p_size of 5 or less (was 10), decided by product on 2027-05-21. [F233]
- Premium brands are Brand#11, Brand#22 and Brand#33. Brand#33 was added by product on 2027-11-19; Brand#11 and Brand#22 date from 2026-06-05. [F100]
- Express ship modes are AIR and FOB (Sales decision, 2027-11-05: FOB counts as express again, with the new carrier). REG AIR stays standard and is NOT express; SHIP is not express either. History: AIR and REG AIR earlier; FOB addition reverted 2026-04-10; AIR only from 2026-12-18; FOB added back 2027-11-05. [F309]
- Core markets are the customer nations UNITED STATES, GERMANY and CHINA. JAPAN left the core markets by a Strategy decision on 2027-09-24. CHINA was added by a Strategy decision on 2026-10-09 (before that: UNITED STATES, GERMANY, JAPAN). Core market questions use the customer's nation. [F053]
- Fiscal year starts on 1 July (board approval, 2027-07-16). FY1995 runs from 1994-07-01 to 1995-06-30. This replaces the 1 April rule (and the older February rule in metrics.md). A slide that used calendar year instead of fiscal year was fixed (latest 2027-10-15); no rule change. [F245]
- Top-N nation lists (e.g. top 10) are ordered by the metric, ties broken by key (latest 2028-01-26). [F002]
- Dashboards can differ when one uses ship date and the other order date; always state the date basis (latest 2028-01-03). [F004]
- Revenue is reported in dollars only; no currency conversion, even if a partner asks for euros (reconfirmed, latest 2028-01-24). [F011]

## Decisions and non-decisions
- Sales proposed that SHIP count as express; this was NOT decided (asked again, latest 2028-01-18, no decision) and SHIP stays non-express. Express is AIR and FOB since the 2027-11-05 Sales decision. [F013]
- Marketing lists of customers with a balance over 4,000, 6,000, 6,500 and 9,000 were one-offs (latest 4,000 list 2027-10-25; latest 9,000 list 2027-11-15; latest 6,000 list 2028-01-20; latest 6,500 list 2028-01-24; earlier lists back to 2026-10-15). They do not change the priority account rule, which is only changed by account management decisions. [F014]
- Marketing's one-off campaign list of UNITED STATES, GERMANY, JAPAN and INDIA (2026-10-02) was not a rule change; INDIA is not a core market. Core markets changed only by Strategy decisions (CHINA added 2026-10-09, JAPAN removed 2027-09-24). [F133]
- Fiscal year history: February start (metrics.md), then 1 April (finance), then 1 July (board, 2027-07-16; current). Finance's proposal to start on 1 January (2026-10-23) was rejected on 2026-11-20 and January is not the rule. [F137]
- Finance proposed a 1 October fiscal year start (2027-12-31). NOT decided; the 1 July rule stays. [F341]
- Net revenue history: originally net of returns, changed to include returned lines (note 0060), then reversed on 2027-04-09 to exclude returned lines again; the current rule is the exclude version above.
- Small part history: p_size of 10 or less (product, 2026-05-22), lowered to 5 or less by product on 2027-05-21.
- Large order history: 300,000, then over 350,000 (Sales, 2026-09-11), then over 250,000 (Sales, 2027-08-13; current). Stale reports quoting 300,000 (latest 2028-03-17) are wrong; the rule is unchanged.
- Late line history: 2-day grace (ops, 2026-07-31), 3 days (ops, 2027-09-10), then 1 day (ops, 2028-04-07; current). [F397]
- Bulk line history: 45, then 40 (ops, 2027-01-01), then 48 (ops, 2027-10-22; current). The 30 proposal of 2026-08-21 was never adopted.

## Access
- Analysts are read-only on the gold schema; write requests are denied (latest seen 2028-04-05). Read access to samples.tpch goes through the analysts group (latest grant 2028-04-05). [F005]
