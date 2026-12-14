# Report catalog

Standard reports, who uses them and what they show. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## Weekly sales flash

- **Audience:** Sales leadership. **Purpose:** Early read on the week.
- **Measures:** net revenue, order count. **Breakdowns:** customer region group.
- **Default filter:** current fiscal week. **Refresh:** Monday 06:00.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which customer region group drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Regional revenue review

- **Audience:** Regional directors. **Purpose:** Revenue trend per region.
- **Measures:** net revenue, gross revenue. **Breakdowns:** region, nation.
- **Default filter:** trailing 12 fiscal periods. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which region drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Segment scorecard

- **Audience:** Marketing. **Purpose:** Which segments grow.
- **Measures:** net revenue, customer count. **Breakdowns:** market segment.
- **Default filter:** fiscal year to date. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which market segment drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Margin bridge

- **Audience:** Finance. **Purpose:** Why margin moved.
- **Measures:** gross margin, supply spend, net revenue. **Breakdowns:** brand, manufacturer.
- **Default filter:** fiscal quarter vs prior year. **Refresh:** quarterly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how gross margin moved against the prior year; which brand drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Supplier performance

- **Audience:** Procurement. **Purpose:** Supplier delivery and cost.
- **Measures:** dispatch punctuality, average supply cost. **Breakdowns:** supplier, supplier nation.
- **Default filter:** trailing 6 periods. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how dispatch punctuality moved against the prior year; which supplier drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Carrier review

- **Audience:** Carrier management. **Purpose:** Mode mix and transit.
- **Measures:** transit time, mode shares. **Breakdowns:** ship mode.
- **Default filter:** trailing 6 periods. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how transit time moved against the prior year; which ship mode drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Delivery quality

- **Audience:** Customer service. **Purpose:** Are customers served on time.
- **Measures:** on-time rate, late lines. **Breakdowns:** customer region group, ship mode.
- **Default filter:** fiscal period. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how on-time rate moved against the prior year; which customer region group drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Returns watch

- **Audience:** Quality. **Purpose:** Returned lines and their cost.
- **Measures:** return rate, returned value. **Breakdowns:** part type, brand.
- **Default filter:** fiscal period. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how return rate moved against the prior year; which part type drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Pricing health

- **Audience:** Pricing. **Purpose:** Discount discipline.
- **Measures:** average discount, discount depth, price realization. **Breakdowns:** brand, segment.
- **Default filter:** fiscal quarter. **Refresh:** quarterly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how average discount moved against the prior year; which brand drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Inventory coverage

- **Audience:** Inventory planning. **Purpose:** Is supply enough.
- **Measures:** available quantity, coverage ratio. **Breakdowns:** part type, container.
- **Default filter:** snapshot. **Refresh:** weekly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how available quantity moved against the prior year; which part type drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Priority account review

- **Audience:** Key account managers. **Purpose:** Health of priority accounts.
- **Measures:** net revenue, orders per customer. **Breakdowns:** nation.
- **Default filter:** fiscal year to date. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which nation drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Express program

- **Audience:** Logistics. **Purpose:** Express shipping use and value.
- **Measures:** net revenue, line count. **Breakdowns:** express vs standard.
- **Default filter:** fiscal quarter. **Refresh:** quarterly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which express vs standard drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Order backlog

- **Audience:** Operations. **Purpose:** Open and partly shipped orders.
- **Measures:** active orders, open lines. **Breakdowns:** order priority.
- **Default filter:** as of today. **Refresh:** daily.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how active orders moved against the prior year; which order priority drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Credit exposure

- **Audience:** Credit control. **Purpose:** Negative balances.
- **Measures:** negative balance customers, average account balance. **Breakdowns:** nation, segment.
- **Default filter:** snapshot. **Refresh:** weekly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how negative balance customers moved against the prior year; which nation drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Clerk productivity

- **Audience:** Sales operations. **Purpose:** Orders taken per clerk.
- **Measures:** order count, lines per order. **Breakdowns:** clerk.
- **Default filter:** fiscal period. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how order count moved against the prior year; which clerk drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Domestic sourcing

- **Audience:** Procurement risk. **Purpose:** Local vs cross-border supply.
- **Measures:** domestic sourcing share. **Breakdowns:** nation.
- **Default filter:** fiscal year. **Refresh:** yearly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how domestic sourcing share moved against the prior year; which nation drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Brand league table

- **Audience:** Product management. **Purpose:** Brand ranking.
- **Measures:** net revenue, gross margin. **Breakdowns:** brand.
- **Default filter:** fiscal year. **Refresh:** yearly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which brand drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Monthly finance pack

- **Audience:** Finance. **Purpose:** Close numbers.
- **Measures:** net revenue, gross margin, supply spend. **Breakdowns:** region group, segment.
- **Default filter:** fiscal period. **Refresh:** monthly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which region group drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Quarterly business review

- **Audience:** Executives. **Purpose:** Headline view.
- **Measures:** all headline metrics. **Breakdowns:** region group, segment.
- **Default filter:** fiscal quarter. **Refresh:** quarterly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how all headline metrics moved against the prior year; which region group drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Annual report extract

- **Audience:** Board. **Purpose:** Year totals and trends.
- **Measures:** net revenue, gross margin, order count. **Breakdowns:** region group.
- **Default filter:** fiscal year. **Refresh:** yearly.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how net revenue moved against the prior year; which region group drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Data quality dashboard

- **Audience:** Data engineering. **Purpose:** Check results.
- **Measures:** check pass rate. **Breakdowns:** check, table.
- **Default filter:** last 30 loads. **Refresh:** daily.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how check pass rate moved against the prior year; which check drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

## Agent usage log

- **Audience:** Data platform. **Purpose:** What assistants were asked.
- **Measures:** questions, queries, failures. **Breakdowns:** agent, user.
- **Default filter:** last 30 days. **Refresh:** daily.
- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.
- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).
- **Questions it answers:** how questions moved against the prior year; which agent drove the change; whether the move is broad or concentrated.
- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.

