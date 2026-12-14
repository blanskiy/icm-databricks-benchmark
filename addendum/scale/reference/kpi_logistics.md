# KPI catalog: logistics

Additional logistics KPIs used in management reporting. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## Dispatch lag

- **Definition:** Days from order date to ship date for a line.
- **SQL:** `AVG(DATEDIFF(l_shipdate, o_orderdate))`
- **Grain:** one line. **Unit:** days.
- **Owner:** Logistics planning. **Target:** <= 60 days. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Orders with many lines count once per line, so large orders weigh more.
- **Related:** Transit time, Promise window.
- **How to read it:** compare dispatch lag with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(DATEDIFF(l_shipdate, o_orderdate)) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute dispatch lag from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Transit time

- **Definition:** Days from ship date to receipt date.
- **SQL:** `AVG(DATEDIFF(l_receiptdate, l_shipdate))`
- **Grain:** one line. **Unit:** days.
- **Owner:** Carrier management. **Target:** <= 15 days. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Receipt date is recorded by the customer site, not the carrier.
- **Related:** Dispatch lag.
- **How to read it:** compare transit time with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(DATEDIFF(l_receiptdate, l_shipdate)) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute transit time from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Promise window

- **Definition:** Days between order date and the date promised to the customer.
- **SQL:** `AVG(DATEDIFF(l_commitdate, o_orderdate))`
- **Grain:** one line. **Unit:** days.
- **Owner:** Customer service. **Target:** 60-90 days. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** A longer window is not better: it is what sales promised.
- **Related:** Dispatch lag, Dispatch punctuality.
- **How to read it:** compare promise window with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(DATEDIFF(l_commitdate, o_orderdate)) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute promise window from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Dispatch punctuality

- **Definition:** Share of lines shipped on or before the commit date (a warehouse measure, not on-time delivery).
- **SQL:** `COUNT_IF(l_shipdate <= l_commitdate) / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Warehouse operations. **Target:** >= 0.6. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Measures the warehouse, not the customer experience. For delivery to the customer use the on-time rate in metrics.md.
- **Related:** Promise window.
- **How to read it:** compare dispatch punctuality with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(l_shipdate <= l_commitdate) / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute dispatch punctuality from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Mode mix: truck share

- **Definition:** Share of lines shipped by TRUCK.
- **SQL:** `COUNT_IF(l_shipmode = 'TRUCK') / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Carrier management. **Target:** 0.10-0.20. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Mode names are upper case in the data.
- **Related:** Mode mix: rail share, Mode mix: ship share.
- **How to read it:** compare mode mix: truck share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(l_shipmode = 'TRUCK') / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute mode mix: truck share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Mode mix: rail share

- **Definition:** Share of lines shipped by RAIL.
- **SQL:** `COUNT_IF(l_shipmode = 'RAIL') / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Carrier management. **Target:** 0.10-0.20. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Rail lanes exist only for some nation pairs in the real business; the sample data spreads modes evenly.
- **Related:** Mode mix: truck share.
- **How to read it:** compare mode mix: rail share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(l_shipmode = 'RAIL') / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute mode mix: rail share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Mode mix: ship share

- **Definition:** Share of lines shipped by SHIP.
- **SQL:** `COUNT_IF(l_shipmode = 'SHIP') / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Carrier management. **Target:** 0.10-0.20. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Ocean freight is consolidated, so line counts overstate the number of sailings.
- **Related:** Mode mix: truck share.
- **How to read it:** compare mode mix: ship share with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(l_shipmode = 'SHIP') / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute mode mix: ship share from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Delivery instruction compliance

- **Definition:** Share of lines whose instruction is DELIVER IN PERSON.
- **SQL:** `COUNT_IF(l_shipinstruct = 'DELIVER IN PERSON') / COUNT(*)`
- **Grain:** one line. **Unit:** fraction.
- **Owner:** Customer service. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Instruction text is free-form upper case; match it exactly.
- **Related:** Transit time.
- **How to read it:** compare delivery instruction compliance with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT_IF(l_shipinstruct = 'DELIVER IN PERSON') / COUNT(*) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute delivery instruction compliance from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Average line quantity

- **Definition:** Units per order line.
- **SQL:** `AVG(l_quantity)`
- **Grain:** one line. **Unit:** units.
- **Owner:** Logistics planning. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Quantities are whole numbers from 1 to 50.
- **Related:** Lines per order.
- **How to read it:** compare average line quantity with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, AVG(l_quantity) AS kpi FROM samples.tpch.<line table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute average line quantity from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

## Lines per order

- **Definition:** Order lines per order.
- **SQL:** `COUNT(*) / COUNT(DISTINCT l_orderkey)`
- **Grain:** one order. **Unit:** lines.
- **Owner:** Logistics planning. **Target:** tracked only. **Review:** monthly in the operations pack.
- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal year in metrics.md when a period is asked.
- **Caveat:** Range is 1 to 7 lines per order.
- **Related:** Average line quantity.
- **How to read it:** compare lines per order with the same fiscal period of the prior year before drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer region, market segment or ship mode to find where a change comes from.
- **Breakdown query shape:** `SELECT <dimension>, COUNT(*) / COUNT(DISTINCT l_orderkey) AS kpi FROM samples.tpch.<order table and joins> WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.
- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. Do not compute lines per order from extracts outside the platform.
- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom contributors. Always state the period and the population counted.

