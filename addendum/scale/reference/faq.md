# Analyst FAQ

Questions analysts often ask about the data. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## Why do return rates drop to zero in later years?

The source marks lines as returned (R) or accepted (A) only up to receipt date 1995-06-17. Later lines carry N (not yet decided). A return rate over a period after that date is therefore not comparable with earlier periods. This is a property of the data, documented in data_quality.md.

## Is o_totalprice the order's revenue?

No. It is a stored order total that includes tax and ignores returns. Revenue metrics are defined in metrics.md from lineitem.

## Which date should I use?

metrics.md sets the dating rules. This FAQ does not repeat them; read the Time section there.

## Why are there customers without orders?

About a third of customer keys never appear in orders. This is by design in the sample data.

## Can I join part directly to supplier?

Only through partsupp, which holds the offers. A part has four suppliers in the sample data.

## How do I find a supplier's nation?

supplier.s_nationkey joins nation.n_nationkey. Sales are reported by the customer's nation unless a question asks for the supplier (rules.md).

## What does order status P mean?

Partly shipped: some lines are fulfilled and some are open.

## Why does a nation appear in two region lists?

It does not. Each nation belongs to exactly one region; see geography.md.

## Are amounts in one currency?

Yes. All money columns are stored in the reporting currency; conversion happens before load.

## How do I count orders correctly when joining lineitem?

Count distinct order keys; a join to lineitem repeats each order once per line.

## What is the difference between order priority and priority accounts?

Order priority (o_orderpriority) is the urgency on one order. Priority accounts are a customer group defined in rules.md. They are unrelated.

## What is the difference between dispatch punctuality and the on-time rate?

Dispatch punctuality compares ship date with commit date and measures the warehouse. The on-time rate in metrics.md is about receipt by the customer. Use the on-time rate for delivery questions.

## Can an agent create a temporary table?

No. Agents run one read-only SELECT per call (access_policy.md).

## Where do brand and manufacturer come from?

From the product catalog; a brand number's first digit is its manufacturer.

## Why does my top-N list change between runs?

Ties. rules.md says how to break them.

