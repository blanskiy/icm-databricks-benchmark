# Business glossary

Plain-language meaning of terms used across reports. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

**Accepted line.** A line the customer kept after receipt (l_returnflag = 'A').

**Account balance.** Money a customer or supplier holds on account with the company. Stored in c_acctbal and s_acctbal. Negative means the party owes the company.

**Accrual.** Recognizing revenue or cost in the period it relates to. All metrics here are on a ship-date basis as metrics.md states.

**Annual run rate.** A period value scaled to a year. Not a defined metric here; state the method when you use it.

**Audit trail.** The record of who changed a definition or a dataset and when.

**Back order.** An order line that could not ship on the first planned date. The sample data does not mark back orders.

**Backlog.** Ordered but not yet shipped work; see active orders in metrics.md.

**Basket.** The set of parts on one order.

**Benchmark period.** The period a KPI is compared against, usually the same fiscal period a year earlier.

**Brand.** A product brand inside a manufacturer, for example Brand#23 belongs to Manufacturer#2.

**Business day.** Monday to Friday excluding company holidays; used in the close calendar.

**Cancellation.** An order withdrawn before shipping. Not present in the sample data.

**Carrier.** The transport company behind a ship mode. The sample data stores the mode only.

**Channel.** How an order reached the company. Not stored in the sample data.

**Churned customer.** A customer with orders in an earlier period and none in a later one. Not a defined metric; define the periods when used.

**Close calendar.** The schedule of month-end and year-end closing tasks; see reporting_calendar.md.

**Cohort.** Customers grouped by the period of their first order.

**Commit date.** The receipt date promised to the customer (l_commitdate).

**Consignment.** Stock held at a customer site but owned by the company. Not present in the sample data.

**Container.** Packaging code of a part, such as SM CASE or JUMBO JAR.

**Contribution.** Revenue minus variable cost. In this company use gross margin as defined in metrics.md.

**Control file.** A small file sent with each extract holding its expected row count.

**Cost of goods sold.** Supply cost of what was sold. In this company it is SUM(ps_supplycost * l_quantity), the cost term of gross margin.

**Credit hold.** A customer blocked from new orders because of an overdue balance. Not stored in the sample data.

**Cross-border sale.** A line where supplier and customer are in different nations.

**Customer region.** The region of the customer's nation. Sales are reported by customer region (rules.md).

**Cut-off date.** The date after which a data property changes, for example the returns cut-off of 1995-06-17.

**Data contract.** The agreed schema and quality checks of a feed.

**Data owner.** The business role accountable for a table's definitions and quality; see access_policy.md.

**Data steward.** The person who maintains definitions and answers questions about a domain.

**Dimension.** A table or column used to break a metric down, such as region or segment.

**Discount.** Price reduction on a line as a fraction of extended price (l_discount).

**Dispatch.** The moment a line leaves the warehouse (l_shipdate).

**Domestic sale.** A line where the supplier and the customer are in the same nation.

**Drop shipment.** A supplier ships straight to the customer. Not distinguished in the sample data.

**Exception report.** A report listing only rows that break a rule.

**Extended price.** Quantity times unit price before discount and tax (l_extendedprice).

**Fact.** A table of events with measures, such as lineitem.

**Fiscal period.** A month of the fiscal year. P1 is the first month of the fiscal year; see reporting_calendar.md.

**Fiscal quarter.** Three fiscal periods. Q1 = P1-P3.

**Forecast.** A projection of a metric. Forecasts are not stored in samples.tpch.

**Freight terms.** Who pays transport. FOB as a ship mode means the customer collects.

**Fulfilled order.** An order whose lines have all shipped (o_orderstatus = 'F').

**Grain.** What one row of a table stands for, for example one order line.

**Handling instruction.** The l_shipinstruct value, such as DELIVER IN PERSON.

**Hard close.** The point after which a period's numbers are final.

**Headline metric.** A metric defined in metrics.md.

**Incoterms.** International trade terms. Not stored in the sample data.

**Inventory snapshot.** Availability at one moment. ps_availqty is a snapshot without history.

**Invoice.** The bill for an order. Not stored in the sample data.

**Key account.** A sales term for large customers. Not a defined segment here; use priority accounts (rules.md) where a definition is needed.

**Landed cost.** Supply cost plus freight and duties. Not available; use supply cost.

**Lane.** A transport route between two locations.

**Lead time.** Days between ordering and receiving. Split into dispatch lag and transit time in kpi_logistics.md.

**Line.** One part on one order: a row of lineitem.

**Line status.** O (open) or F (fulfilled) for a line (l_linestatus).

**List price.** The catalog price of a part (p_retailprice).

**Manufacturer.** The maker of a part, Manufacturer#1 to #5.

**Market segment.** The customer's industry group (c_mktsegment).

**Master data.** Slow-changing reference tables: customer, supplier, part, nation, region.

**Mix effect.** Change in a total caused by a shift in the share of its parts.

**Nation.** A country; 25 in the data.

**Offer.** A part offered by a supplier at a supply cost: a row of partsupp.

**Open order.** An order with no line shipped yet (o_orderstatus = 'O').

**Order.** One purchase by one customer: a row of orders.

**Order date.** Date the order was placed (o_orderdate).

**Order priority.** The urgency the customer chose, 1-URGENT to 5-LOW. Unrelated to priority accounts.

**Outlier.** A value far from the rest; investigate before excluding.

**Pack.** A recurring set of reports published together.

**Part.** A product in the catalog: a row of part.

**Part type.** Three-word description of a part's finish, property and metal.

**Partly shipped order.** An order with some lines shipped and some not (o_orderstatus = 'P').

**Price realization.** How close the selling price is to list price; see kpi_inventory.md.

**Prior year.** The same fiscal period one fiscal year earlier.

**Procurement.** Buying parts from suppliers.

**Promise.** The commit date given to the customer.

**Purchase order.** The company's order to a supplier. Not stored in the sample data.

**Quantity.** Units on a line (l_quantity).

**Receipt date.** Date the customer received a line (l_receiptdate).

**Reconciliation.** Checking that two sources agree, for example order totals against line sums.

**Region.** A group of nations; five in the data.

**Reporting currency.** The single currency all money columns are stored in.

**Restatement.** Changing a closed period's numbers; needs finance approval.

**Returned line.** A line sent back by the customer (l_returnflag = 'R').

**Run rate.** See annual run rate.

**Seasonality.** Repeating patterns within a year.

**Service level.** A promised standard, such as data arriving by 06:00.

**Ship date.** Date a line left the warehouse (l_shipdate).

**Ship mode.** Transport mode of a line (l_shipmode).

**Ship priority.** Always 0 in the sample data (o_shippriority).

**Snapshot.** A table that holds current values only, without history.

**Soft close.** A preliminary close before final adjustments.

**Source of truth.** The single place a definition or a value is maintained. For metrics: metrics.md and rules.md.

**Spend.** Money paid to suppliers; see supply spend in kpi_supplier.md.

**Steward.** See data steward.

**Supplier.** A company that supplies parts: a row of supplier.

**Supplier region.** The region of the supplier's nation. Use it only when a question asks for the supplier's region.

**Supply cost.** Cost per unit of a part from a supplier (ps_supplycost).

**Surrogate key.** A meaningless numeric key, such as c_custkey.

**Tax.** Tax rate on a line (l_tax). No revenue metric includes tax.

**Trend.** Direction of a metric over consecutive periods.

**Unit price.** Extended price divided by quantity.

**Variance.** Difference between actual and a comparison value.

**Volume.** Quantity shipped, in units.

**Warehouse.** Where lines ship from. Not stored in the sample data.

**Week to date.** From the start of the current week to today.

**Year over year.** Compared with the same period one fiscal year earlier.

