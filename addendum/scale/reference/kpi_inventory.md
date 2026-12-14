# KPI catalog: inventory and pricing

Additional inventory and pricing KPIs used in management reporting. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## Available quantity

- **Definition:** Units on offer across all part-supplier pairs.
- **SQL:** `SUM(ps_availqty)`
- **Grain:** one part-supplier. **Unit:** units.
- **Owner:** Inventory planning. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** A snapshot: the sample data has no history of availability.
- **Related:** Coverage ratio.
- **How to read it:** compare available quantity with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, SUM(ps_availqty) AS kpi FROM samples.tpch.<part-supplier table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute available quantity from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Coverage ratio

- **Definition:** Available quantity / quantity shipped in the period.
- **SQL:** `SUM(ps_availqty) / SUM(l_quantity)`
- **Grain:** one part. **Unit:** ratio.
- **Owner:** Inventory planning. **Target:** >= 1.0. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Mixing a snapshot with a period flow: compare like-sized periods only.
- **Related:** Available quantity.
- **How to read it:** compare coverage ratio with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, SUM(ps_availqty) / SUM(l_quantity) AS kpi FROM samples.tpch.<part table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute coverage ratio from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Parts without offers

- **Definition:** Parts with no row in partsupp.
- **SQL:** `COUNT(*) FILTER (WHERE no partsupp row)`
- **Grain:** one part. **Unit:** count.
- **Owner:** Master data. **Target:** 0. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Expected to be zero in the sample data.
- **Related:** Offers per part.
- **How to read it:** compare parts without offers with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(*) FILTER (WHERE no partsupp row) AS kpi FROM samples.tpch.<part table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute parts without offers from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Average part size

- **Definition:** Mean size of parts.
- **SQL:** `AVG(p_size)`
- **Grain:** one part. **Unit:** size units.
- **Owner:** Product management. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Sizes range from 1 to 50.
- **Related:** Container mix.
- **How to read it:** compare average part size with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(p_size) AS kpi FROM samples.tpch.<part table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute average part size from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Container mix: large share

- **Definition:** Share of parts in LG containers.
- **SQL:** `COUNT_IF(p_container LIKE 'LG%') / COUNT(*)`
- **Grain:** one part. **Unit:** fraction.
- **Owner:** Packaging. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Container codes start with SM, MED, LG, JUMBO or WRAP.
- **Related:** Average part size.
- **How to read it:** compare container mix: large share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(p_container LIKE 'LG%') / COUNT(*) AS kpi FROM samples.tpch.<part table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute container mix: large share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Retail price index

- **Definition:** Mean list price of parts.
- **SQL:** `AVG(p_retailprice)`
- **Grain:** one part. **Unit:** money.
- **Owner:** Pricing. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** List price of the part, not the price on any order.
- **Related:** Price realization.
- **How to read it:** compare retail price index with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(p_retailprice) AS kpi FROM samples.tpch.<part table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute retail price index from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Price realization

- **Definition:** Extended price per unit / retail price.
- **SQL:** `SUM(l_extendedprice) / SUM(l_quantity * p_retailprice)`
- **Grain:** one line. **Unit:** ratio.
- **Owner:** Pricing. **Target:** ~1.0. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Before discount; above 1.0 means sold above list.
- **Related:** Retail price index.
- **How to read it:** compare price realization with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, SUM(l_extendedprice) / SUM(l_quantity * p_retailprice) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute price realization from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Average discount

- **Definition:** Mean discount on lines.
- **SQL:** `AVG(l_discount)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Pricing. **Target:** <= 0.05. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Discount is a fraction from 0 to 0.10.
- **Related:** Discount depth.
- **How to read it:** compare average discount with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(l_discount) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute average discount from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Discount depth

- **Definition:** Share of lines with a discount of 0.08 or more.
- **SQL:** `COUNT_IF(l_discount >= 0.08) / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Pricing. **Target:** <= 0.30. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Uses the stored discount, not a recomputed one.
- **Related:** Average discount.
- **How to read it:** compare discount depth with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(l_discount >= 0.08) / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute discount depth from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Tax burden

- **Definition:** Mean tax rate on lines.
- **SQL:** `AVG(l_tax)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Tax. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Tax is never part of any revenue metric in metrics.md.
- **Related:** Average discount.
- **How to read it:** compare tax burden with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(l_tax) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute tax burden from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

