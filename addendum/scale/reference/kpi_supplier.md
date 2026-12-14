# KPI catalog: supplier

Additional supplier KPIs used in management reporting. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## Supplier count

- **Definition:** Distinct suppliers with at least one shipped line.
- **SQL:** `COUNT(DISTINCT l_suppkey)`
- **Grain:** one supplier. **Unit:** count.
- **Owner:** Procurement. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Suppliers with no lines in the period are not counted.
- **Related:** Active supplier ratio.
- **How to read it:** compare supplier count with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(DISTINCT l_suppkey) AS kpi FROM samples.tpch.<supplier table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute supplier count from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Active supplier ratio

- **Definition:** Suppliers with lines in the period / all suppliers.
- **SQL:** `COUNT(DISTINCT l_suppkey) / (SELECT COUNT(*) FROM samples.tpch.supplier)`
- **Grain:** one supplier. **Unit:** fraction.
- **Owner:** Procurement. **Target:** >= 0.95. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** The denominator is the whole supplier table, not filtered by nation.
- **Related:** Supplier count.
- **How to read it:** compare active supplier ratio with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(DISTINCT l_suppkey) / (SELECT COUNT(*) FROM samples.tpch.supplier) AS kpi FROM samples.tpch.<supplier table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute active supplier ratio from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Supplier concentration (top 10 share)

- **Definition:** Share of shipped quantity from the 10 largest suppliers.
- **SQL:** `top-10 SUM(l_quantity) / SUM(l_quantity)`
- **Grain:** one supplier. **Unit:** fraction.
- **Owner:** Procurement risk. **Target:** <= 0.05. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Rank suppliers by shipped quantity in the same period first.
- **Related:** Supplier count.
- **How to read it:** compare supplier concentration (top 10 share) with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, top-10 SUM(l_quantity) / SUM(l_quantity) AS kpi FROM samples.tpch.<supplier table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute supplier concentration (top 10 share) from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Average supply cost

- **Definition:** Mean supply cost per unit across part-supplier offers.
- **SQL:** `AVG(ps_supplycost)`
- **Grain:** one part-supplier. **Unit:** money per unit.
- **Owner:** Procurement. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** This is the offer list, not what was actually bought; weight by quantity for spend.
- **Related:** Supply spend.
- **How to read it:** compare average supply cost with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(ps_supplycost) AS kpi FROM samples.tpch.<part-supplier table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute average supply cost from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Supply spend

- **Definition:** Supply cost of shipped quantity.
- **SQL:** `SUM(ps_supplycost * l_quantity)`
- **Grain:** one line. **Unit:** money.
- **Owner:** Finance. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Join partsupp on part and supplier. This is the cost term inside gross margin; it is not a revenue measure.
- **Related:** Average supply cost.
- **How to read it:** compare supply spend with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, SUM(ps_supplycost * l_quantity) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute supply spend from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Supplier balance at risk

- **Definition:** Count of suppliers with a negative account balance.
- **SQL:** `COUNT_IF(s_acctbal < 0)`
- **Grain:** one supplier. **Unit:** count.
- **Owner:** Treasury. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Balances are in the company's reporting currency.
- **Related:** Supplier count.
- **How to read it:** compare supplier balance at risk with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(s_acctbal < 0) AS kpi FROM samples.tpch.<supplier table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute supplier balance at risk from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Offers per part

- **Definition:** Supplier offers per part.
- **SQL:** `COUNT(*) / COUNT(DISTINCT ps_partkey)`
- **Grain:** one part. **Unit:** offers.
- **Owner:** Procurement. **Target:** 4. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** The sample data has exactly four suppliers per part.
- **Related:** Average supply cost.
- **How to read it:** compare offers per part with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(*) / COUNT(DISTINCT ps_partkey) AS kpi FROM samples.tpch.<part table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute offers per part from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Cheapest-offer share

- **Definition:** Share of lines bought from the cheapest offer for that part.
- **SQL:** `COUNT_IF(ps_supplycost = min cost for the part) / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Procurement. **Target:** >= 0.25. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Compute the minimum cost per part with a window function over partsupp.
- **Related:** Average supply cost.
- **How to read it:** compare cheapest-offer share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(ps_supplycost = min cost for the part) / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute cheapest-offer share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Supplier nation spread

- **Definition:** Distinct supplier nations with shipped lines.
- **SQL:** `COUNT(DISTINCT s_nationkey)`
- **Grain:** one nation. **Unit:** count.
- **Owner:** Procurement risk. **Target:** 25. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Uses the supplier's nation, not the customer's.
- **Related:** Supplier count.
- **How to read it:** compare supplier nation spread with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(DISTINCT s_nationkey) AS kpi FROM samples.tpch.<nation table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute supplier nation spread from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Domestic sourcing share

- **Definition:** Share of lines where supplier and customer are in the same nation.
- **SQL:** `COUNT_IF(s_nationkey = c_nationkey) / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Procurement risk. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Needs both the supplier and the customer joins.
- **Related:** Supplier nation spread.
- **How to read it:** compare domestic sourcing share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(s_nationkey = c_nationkey) / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute domestic sourcing share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

