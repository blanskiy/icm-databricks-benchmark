# KPI catalog: customer

Additional customer KPIs used in management reporting. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## Customer count

- **Definition:** Distinct customers with at least one order.
- **SQL:** `COUNT(DISTINCT o_custkey)`
- **Grain:** one customer. **Unit:** count.
- **Owner:** Sales operations. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** About a third of customers never order in the sample data.
- **Related:** Ordering customer ratio.
- **How to read it:** compare customer count with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(DISTINCT o_custkey) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute customer count from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Ordering customer ratio

- **Definition:** Customers with orders / all customers.
- **SQL:** `COUNT(DISTINCT o_custkey) / (SELECT COUNT(*) FROM samples.tpch.customer)`
- **Grain:** one customer. **Unit:** fraction.
- **Owner:** Sales operations. **Target:** >= 0.65. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Denominator is the whole customer table.
- **Related:** Customer count.
- **How to read it:** compare ordering customer ratio with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(DISTINCT o_custkey) / (SELECT COUNT(*) FROM samples.tpch.customer) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute ordering customer ratio from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Orders per customer

- **Definition:** Orders per ordering customer.
- **SQL:** `COUNT(DISTINCT o_orderkey) / COUNT(DISTINCT o_custkey)`
- **Grain:** one customer. **Unit:** orders.
- **Owner:** Sales operations. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Only customers with at least one order are in the denominator.
- **Related:** Customer count.
- **How to read it:** compare orders per customer with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(DISTINCT o_orderkey) / COUNT(DISTINCT o_custkey) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute orders per customer from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Negative balance customers

- **Definition:** Customers with a negative account balance.
- **SQL:** `COUNT_IF(c_acctbal < 0)`
- **Grain:** one customer. **Unit:** count.
- **Owner:** Credit control. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Not the same as priority accounts (see rules.md).
- **Related:** Average account balance.
- **How to read it:** compare negative balance customers with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(c_acctbal < 0) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute negative balance customers from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Average account balance

- **Definition:** Mean customer account balance.
- **SQL:** `AVG(c_acctbal)`
- **Grain:** one customer. **Unit:** money.
- **Owner:** Credit control. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Balances range from about -1,000 to 10,000.
- **Related:** Negative balance customers.
- **How to read it:** compare average account balance with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(c_acctbal) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute average account balance from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Segment mix: household share

- **Definition:** Share of customers in segment HOUSEHOLD.
- **SQL:** `COUNT_IF(c_mktsegment = 'HOUSEHOLD') / COUNT(*)`
- **Grain:** one customer. **Unit:** fraction.
- **Owner:** Marketing. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Five segments: AUTOMOBILE, BUILDING, FURNITURE, HOUSEHOLD, MACHINERY.
- **Related:** Segment mix: automobile share.
- **How to read it:** compare segment mix: household share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(c_mktsegment = 'HOUSEHOLD') / COUNT(*) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute segment mix: household share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Segment mix: automobile share

- **Definition:** Share of customers in segment AUTOMOBILE.
- **SQL:** `COUNT_IF(c_mktsegment = 'AUTOMOBILE') / COUNT(*)`
- **Grain:** one customer. **Unit:** fraction.
- **Owner:** Marketing. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Segments are upper case in the data.
- **Related:** Segment mix: household share.
- **How to read it:** compare segment mix: automobile share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(c_mktsegment = 'AUTOMOBILE') / COUNT(*) AS kpi FROM samples.tpch.<customer table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute segment mix: automobile share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Urgent order share

- **Definition:** Share of orders with priority 1-URGENT.
- **SQL:** `COUNT_IF(o_orderpriority = '1-URGENT') / COUNT(*)`
- **Grain:** one order. **Unit:** fraction.
- **Owner:** Customer service. **Target:** <= 0.20. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Priority values carry their number prefix, for example '1-URGENT'.
- **Related:** High-priority order share.
- **How to read it:** compare urgent order share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(o_orderpriority = '1-URGENT') / COUNT(*) AS kpi FROM samples.tpch.<order table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute urgent order share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## High-priority order share

- **Definition:** Share of orders with priority 1-URGENT or 2-HIGH.
- **SQL:** `COUNT_IF(o_orderpriority IN ('1-URGENT', '2-HIGH')) / COUNT(*)`
- **Grain:** one order. **Unit:** fraction.
- **Owner:** Customer service. **Target:** <= 0.40. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Order priority is not account priority; priority accounts are defined in rules.md.
- **Related:** Urgent order share.
- **How to read it:** compare high-priority order share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(o_orderpriority IN ('1-URGENT', '2-HIGH')) / COUNT(*) AS kpi FROM samples.tpch.<order table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute high-priority order share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Order value at list

- **Definition:** Mean stored order total.
- **SQL:** `AVG(o_totalprice)`
- **Grain:** one order. **Unit:** money.
- **Owner:** Sales operations. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** o_totalprice includes tax and ignores returns; it is NOT average order value (AOV), which metrics.md defines from net revenue.
- **Related:** Orders per customer.
- **How to read it:** compare order value at list with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(o_totalprice) AS kpi FROM samples.tpch.<order table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute order value at list from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

