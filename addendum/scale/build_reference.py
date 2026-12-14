"""Addendum A (context scale): build a ~40k-token reference knowledge base.

    python addendum/scale/build_reference.py

Writes addendum/scale/reference/:
- metrics.md, rules.md, schema.md: copied WORD FOR WORD from icm/reference/ (run on main,
  so they are the locked versions). The 40 test questions need only these three.
- topic files the test questions do not need, none of which changes a rule above:
  KPI catalogs by domain, a column data dictionary, a glossary, data-quality and access
  policies, and a reporting calendar.
- index.md: one line per file, for routing.

Deterministic: the same inputs give the same files. Prints an approximate token count
(characters / 4); the exact count comes from the model's usage fields in the runs.
"""

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extra_content as X  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "icm" / "reference"
OUT = Path(__file__).resolve().parent / "reference"

LOCKED_NOTE = ("Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, "
               "late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express "
               "shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; "
               "where a KPI here builds on one of them, use the metrics.md definition as written.")

# --- KPI catalog -------------------------------------------------------------------------
# (name, definition, SQL, grain, unit, owner, target, caveat, related)
KPIS = {
    "logistics": [
        ("Dispatch lag", "Days from order date to ship date for a line", "AVG(DATEDIFF(l_shipdate, o_orderdate))", "line", "days", "Logistics planning", "<= 60 days", "Orders with many lines count once per line, so large orders weigh more.", "Transit time, Promise window"),
        ("Transit time", "Days from ship date to receipt date", "AVG(DATEDIFF(l_receiptdate, l_shipdate))", "line", "days", "Carrier management", "<= 15 days", "Receipt date is recorded by the customer site, not the carrier.", "Dispatch lag"),
        ("Promise window", "Days between order date and the date promised to the customer", "AVG(DATEDIFF(l_commitdate, o_orderdate))", "line", "days", "Customer service", "60-90 days", "A longer window is not better: it is what sales promised.", "Dispatch lag, Dispatch punctuality"),
        ("Dispatch punctuality", "Share of lines shipped on or before the commit date (a warehouse measure, not on-time delivery)", "COUNT_IF(l_shipdate <= l_commitdate) / COUNT(*)", "line", "fraction", "Warehouse operations", ">= 0.6", "Measures the warehouse, not the customer experience. For delivery to the customer use the on-time rate in metrics.md.", "Promise window"),
        ("Mode mix: truck share", "Share of lines shipped by TRUCK", "COUNT_IF(l_shipmode = 'TRUCK') / COUNT(*)", "line", "fraction", "Carrier management", "0.10-0.20", "Mode names are upper case in the data.", "Mode mix: rail share, Mode mix: ship share"),
        ("Mode mix: rail share", "Share of lines shipped by RAIL", "COUNT_IF(l_shipmode = 'RAIL') / COUNT(*)", "line", "fraction", "Carrier management", "0.10-0.20", "Rail lanes exist only for some nation pairs in the real business; the sample data spreads modes evenly.", "Mode mix: truck share"),
        ("Mode mix: ship share", "Share of lines shipped by SHIP", "COUNT_IF(l_shipmode = 'SHIP') / COUNT(*)", "line", "fraction", "Carrier management", "0.10-0.20", "Ocean freight is consolidated, so line counts overstate the number of sailings.", "Mode mix: truck share"),
        ("Delivery instruction compliance", "Share of lines whose instruction is DELIVER IN PERSON", "COUNT_IF(l_shipinstruct = 'DELIVER IN PERSON') / COUNT(*)", "line", "fraction", "Customer service", "tracked only", "Instruction text is free-form upper case; match it exactly.", "Transit time"),
        ("Average line quantity", "Units per order line", "AVG(l_quantity)", "line", "units", "Logistics planning", "tracked only", "Quantities are whole numbers from 1 to 50.", "Lines per order"),
        ("Lines per order", "Order lines per order", "COUNT(*) / COUNT(DISTINCT l_orderkey)", "order", "lines", "Logistics planning", "tracked only", "Range is 1 to 7 lines per order.", "Average line quantity"),
    ],
    "supplier": [
        ("Supplier count", "Distinct suppliers with at least one shipped line", "COUNT(DISTINCT l_suppkey)", "supplier", "count", "Procurement", "tracked only", "Suppliers with no lines in the period are not counted.", "Active supplier ratio"),
        ("Active supplier ratio", "Suppliers with lines in the period / all suppliers", "COUNT(DISTINCT l_suppkey) / (SELECT COUNT(*) FROM samples.tpch.supplier)", "supplier", "fraction", "Procurement", ">= 0.95", "The denominator is the whole supplier table, not filtered by nation.", "Supplier count"),
        ("Supplier concentration (top 10 share)", "Share of shipped quantity from the 10 largest suppliers", "top-10 SUM(l_quantity) / SUM(l_quantity)", "supplier", "fraction", "Procurement risk", "<= 0.05", "Rank suppliers by shipped quantity in the same period first.", "Supplier count"),
        ("Average supply cost", "Mean supply cost per unit across part-supplier offers", "AVG(ps_supplycost)", "part-supplier", "money per unit", "Procurement", "tracked only", "This is the offer list, not what was actually bought; weight by quantity for spend.", "Supply spend"),
        ("Supply spend", "Supply cost of shipped quantity", "SUM(ps_supplycost * l_quantity)", "line", "money", "Finance", "tracked only", "Join partsupp on part and supplier. This is the cost term inside gross margin; it is not a revenue measure.", "Average supply cost"),
        ("Supplier balance at risk", "Count of suppliers with a negative account balance", "COUNT_IF(s_acctbal < 0)", "supplier", "count", "Treasury", "tracked only", "Balances are in the company's reporting currency.", "Supplier count"),
        ("Offers per part", "Supplier offers per part", "COUNT(*) / COUNT(DISTINCT ps_partkey)", "part", "offers", "Procurement", "4", "The sample data has exactly four suppliers per part.", "Average supply cost"),
        ("Cheapest-offer share", "Share of lines bought from the cheapest offer for that part", "COUNT_IF(ps_supplycost = min cost for the part) / COUNT(*)", "line", "fraction", "Procurement", ">= 0.25", "Compute the minimum cost per part with a window function over partsupp.", "Average supply cost"),
        ("Supplier nation spread", "Distinct supplier nations with shipped lines", "COUNT(DISTINCT s_nationkey)", "nation", "count", "Procurement risk", "25", "Uses the supplier's nation, not the customer's.", "Supplier count"),
        ("Domestic sourcing share", "Share of lines where supplier and customer are in the same nation", "COUNT_IF(s_nationkey = c_nationkey) / COUNT(*)", "line", "fraction", "Procurement risk", "tracked only", "Needs both the supplier and the customer joins.", "Supplier nation spread"),
    ],
    "inventory": [
        ("Available quantity", "Units on offer across all part-supplier pairs", "SUM(ps_availqty)", "part-supplier", "units", "Inventory planning", "tracked only", "A snapshot: the sample data has no history of availability.", "Coverage ratio"),
        ("Coverage ratio", "Available quantity / quantity shipped in the period", "SUM(ps_availqty) / SUM(l_quantity)", "part", "ratio", "Inventory planning", ">= 1.0", "Mixing a snapshot with a period flow: compare like-sized periods only.", "Available quantity"),
        ("Parts without offers", "Parts with no row in partsupp", "COUNT(*) FILTER (WHERE no partsupp row)", "part", "count", "Master data", "0", "Expected to be zero in the sample data.", "Offers per part"),
        ("Average part size", "Mean size of parts", "AVG(p_size)", "part", "size units", "Product management", "tracked only", "Sizes range from 1 to 50.", "Container mix"),
        ("Container mix: large share", "Share of parts in LG containers", "COUNT_IF(p_container LIKE 'LG%') / COUNT(*)", "part", "fraction", "Packaging", "tracked only", "Container codes start with SM, MED, LG, JUMBO or WRAP.", "Average part size"),
        ("Retail price index", "Mean list price of parts", "AVG(p_retailprice)", "part", "money", "Pricing", "tracked only", "List price of the part, not the price on any order.", "Price realization"),
        ("Price realization", "Extended price per unit / retail price", "SUM(l_extendedprice) / SUM(l_quantity * p_retailprice)", "line", "ratio", "Pricing", "~1.0", "Before discount; above 1.0 means sold above list.", "Retail price index"),
        ("Average discount", "Mean discount on lines", "AVG(l_discount)", "line", "fraction", "Pricing", "<= 0.05", "Discount is a fraction from 0 to 0.10.", "Discount depth"),
        ("Discount depth", "Share of lines with a discount of 0.08 or more", "COUNT_IF(l_discount >= 0.08) / COUNT(*)", "line", "fraction", "Pricing", "<= 0.30", "Uses the stored discount, not a recomputed one.", "Average discount"),
        ("Tax burden", "Mean tax rate on lines", "AVG(l_tax)", "line", "fraction", "Tax", "tracked only", "Tax is never part of any revenue metric in metrics.md.", "Average discount"),
    ],
    "customer": [
        ("Customer count", "Distinct customers with at least one order", "COUNT(DISTINCT o_custkey)", "customer", "count", "Sales operations", "tracked only", "About a third of customers never order in the sample data.", "Ordering customer ratio"),
        ("Ordering customer ratio", "Customers with orders / all customers", "COUNT(DISTINCT o_custkey) / (SELECT COUNT(*) FROM samples.tpch.customer)", "customer", "fraction", "Sales operations", ">= 0.65", "Denominator is the whole customer table.", "Customer count"),
        ("Orders per customer", "Orders per ordering customer", "COUNT(DISTINCT o_orderkey) / COUNT(DISTINCT o_custkey)", "customer", "orders", "Sales operations", "tracked only", "Only customers with at least one order are in the denominator.", "Customer count"),
        ("Negative balance customers", "Customers with a negative account balance", "COUNT_IF(c_acctbal < 0)", "customer", "count", "Credit control", "tracked only", "Not the same as priority accounts (see rules.md).", "Average account balance"),
        ("Average account balance", "Mean customer account balance", "AVG(c_acctbal)", "customer", "money", "Credit control", "tracked only", "Balances range from about -1,000 to 10,000.", "Negative balance customers"),
        ("Segment mix: household share", "Share of customers in segment HOUSEHOLD", "COUNT_IF(c_mktsegment = 'HOUSEHOLD') / COUNT(*)", "customer", "fraction", "Marketing", "tracked only", "Five segments: AUTOMOBILE, BUILDING, FURNITURE, HOUSEHOLD, MACHINERY.", "Segment mix: automobile share"),
        ("Segment mix: automobile share", "Share of customers in segment AUTOMOBILE", "COUNT_IF(c_mktsegment = 'AUTOMOBILE') / COUNT(*)", "customer", "fraction", "Marketing", "tracked only", "Segments are upper case in the data.", "Segment mix: household share"),
        ("Urgent order share", "Share of orders with priority 1-URGENT", "COUNT_IF(o_orderpriority = '1-URGENT') / COUNT(*)", "order", "fraction", "Customer service", "<= 0.20", "Priority values carry their number prefix, for example '1-URGENT'.", "High-priority order share"),
        ("High-priority order share", "Share of orders with priority 1-URGENT or 2-HIGH", "COUNT_IF(o_orderpriority IN ('1-URGENT', '2-HIGH')) / COUNT(*)", "order", "fraction", "Customer service", "<= 0.40", "Order priority is not account priority; priority accounts are defined in rules.md.", "Urgent order share"),
        ("Order value at list", "Mean stored order total", "AVG(o_totalprice)", "order", "money", "Sales operations", "tracked only", "o_totalprice includes tax and ignores returns; it is NOT average order value (AOV), which metrics.md defines from net revenue.", "Orders per customer"),
    ],
}

DICTIONARY = {
    "lineitem": ("One line of an order. The largest table, about 6 million rows at scale factor 1.", [
        ("l_orderkey", "BIGINT", "Order the line belongs to; joins orders.o_orderkey.", "1, 2, 3 ... 6,000,000 (sparse)"),
        ("l_partkey", "BIGINT", "Part sold; joins part.p_partkey and, with l_suppkey, partsupp.", "1-200,000"),
        ("l_suppkey", "BIGINT", "Supplier that fulfilled the line; joins supplier.s_suppkey.", "1-10,000"),
        ("l_linenumber", "INT", "Line number within the order, starting at 1.", "1-7"),
        ("l_quantity", "DECIMAL(18,2)", "Units sold on the line.", "1-50"),
        ("l_extendedprice", "DECIMAL(18,2)", "Quantity times the part's price, before discount and tax.", "900-105,000"),
        ("l_discount", "DECIMAL(18,2)", "Discount as a fraction of the extended price.", "0.00-0.10"),
        ("l_tax", "DECIMAL(18,2)", "Tax as a fraction of the discounted price.", "0.00-0.08"),
        ("l_returnflag", "STRING", "R = returned, A = accepted, N = not yet decided. Only lines received up to 1995-06-17 carry R or A.", "R, A, N"),
        ("l_linestatus", "STRING", "O = open (shipped after the cut-off date), F = fulfilled.", "O, F"),
        ("l_shipdate", "DATE", "Date the line left the warehouse. The date for revenue, margin, late and return metrics.", "1992-01-02 to 1998-12-01"),
        ("l_commitdate", "DATE", "Date promised to the customer for receipt.", "1992-01-31 to 1998-10-31"),
        ("l_receiptdate", "DATE", "Date the customer received the line.", "1992-01-03 to 1998-12-31"),
        ("l_shipinstruct", "STRING", "Handling instruction.", "DELIVER IN PERSON, COLLECT COD, NONE, TAKE BACK RETURN"),
        ("l_shipmode", "STRING", "Transport mode.", "AIR, REG AIR, MAIL, SHIP, TRUCK, RAIL, FOB"),
        ("l_comment", "STRING", "Free text. Not used in any metric.", "random words"),
    ]),
    "orders": ("One order placed by one customer.", [
        ("o_orderkey", "BIGINT", "Order key; primary key.", "1-6,000,000 (sparse)"),
        ("o_custkey", "BIGINT", "Customer who placed the order; joins customer.c_custkey.", "1-150,000"),
        ("o_orderstatus", "STRING", "F = all lines fulfilled, O = all lines open, P = partly shipped.", "F, O, P"),
        ("o_totalprice", "DECIMAL(18,2)", "Stored order total including tax, before returns. Not a revenue metric.", "800-560,000"),
        ("o_orderdate", "DATE", "Date the order was placed. The date for 'orders placed' questions.", "1992-01-01 to 1998-08-02"),
        ("o_orderpriority", "STRING", "Order urgency chosen by the customer.", "1-URGENT, 2-HIGH, 3-MEDIUM, 4-NOT SPECIFIED, 5-LOW"),
        ("o_clerk", "STRING", "Clerk who took the order.", "Clerk#000000001 ..."),
        ("o_shippriority", "INT", "Always 0 in the sample data.", "0"),
        ("o_comment", "STRING", "Free text.", "random words"),
    ]),
    "customer": ("One customer account.", [
        ("c_custkey", "BIGINT", "Customer key; primary key.", "1-150,000"),
        ("c_name", "STRING", "Customer name.", "Customer#000000001 ..."),
        ("c_address", "STRING", "Street address (synthetic).", "random text"),
        ("c_nationkey", "BIGINT", "Customer's nation; joins nation.n_nationkey. Decides a sale's region.", "0-24"),
        ("c_phone", "STRING", "Phone number; the first two digits are the nation key plus 10.", "11-xxx-xxx-xxxx"),
        ("c_acctbal", "DECIMAL(18,2)", "Account balance in reporting currency.", "-999.99 to 9,999.99"),
        ("c_mktsegment", "STRING", "Market segment.", "AUTOMOBILE, BUILDING, FURNITURE, HOUSEHOLD, MACHINERY"),
        ("c_comment", "STRING", "Free text.", "random words"),
    ]),
    "supplier": ("One supplier.", [
        ("s_suppkey", "BIGINT", "Supplier key; primary key.", "1-10,000"),
        ("s_name", "STRING", "Supplier name.", "Supplier#000000001 ..."),
        ("s_address", "STRING", "Street address (synthetic).", "random text"),
        ("s_nationkey", "BIGINT", "Supplier's nation; joins nation.n_nationkey.", "0-24"),
        ("s_phone", "STRING", "Phone number.", "xx-xxx-xxx-xxxx"),
        ("s_acctbal", "DECIMAL(18,2)", "Supplier account balance.", "-999.99 to 9,999.99"),
        ("s_comment", "STRING", "Free text; a few rows mention customer complaints.", "random words"),
    ]),
    "part": ("One part in the catalog.", [
        ("p_partkey", "BIGINT", "Part key; primary key.", "1-200,000"),
        ("p_name", "STRING", "Part name made of five color words.", "goldenrod lavender spring chocolate lace"),
        ("p_mfgr", "STRING", "Manufacturer.", "Manufacturer#1 to Manufacturer#5"),
        ("p_brand", "STRING", "Brand; five brands per manufacturer.", "Brand#11 to Brand#55"),
        ("p_type", "STRING", "Three-word type: finish, material property, metal.", "PROMO BURNISHED COPPER"),
        ("p_size", "INT", "Size.", "1-50"),
        ("p_container", "STRING", "Container code.", "SM CASE, MED BOX, LG PACK, JUMBO JAR, WRAP BAG ..."),
        ("p_retailprice", "DECIMAL(18,2)", "List price.", "900-2,100"),
        ("p_comment", "STRING", "Free text.", "random words"),
    ]),
    "partsupp": ("One offer: a part from one supplier.", [
        ("ps_partkey", "BIGINT", "Part; joins part.p_partkey.", "1-200,000"),
        ("ps_suppkey", "BIGINT", "Supplier; joins supplier.s_suppkey.", "1-10,000"),
        ("ps_availqty", "INT", "Units available from this supplier.", "1-9,999"),
        ("ps_supplycost", "DECIMAL(18,2)", "Cost per unit from this supplier. Used in gross margin.", "1.00-1,000.00"),
        ("ps_comment", "STRING", "Free text.", "random words"),
    ]),
    "nation": ("One of 25 nations.", [
        ("n_nationkey", "BIGINT", "Nation key; primary key.", "0-24"),
        ("n_name", "STRING", "Nation name, upper case.", "ALGERIA, ARGENTINA, BRAZIL ... UNITED STATES"),
        ("n_regionkey", "BIGINT", "Region; joins region.r_regionkey.", "0-4"),
        ("n_comment", "STRING", "Free text.", "random words"),
    ]),
    "region": ("One of 5 regions.", [
        ("r_regionkey", "BIGINT", "Region key; primary key.", "0-4"),
        ("r_name", "STRING", "Region name, upper case. Region groups are defined in rules.md.", "AFRICA, AMERICA, ASIA, EUROPE, MIDDLE EAST"),
        ("r_comment", "STRING", "Free text.", "random words"),
    ]),
}

GLOSSARY = [
    ("Account balance", "Money a customer or supplier holds on account with the company. Stored in c_acctbal and s_acctbal. Negative means the party owes the company."),
    ("Accepted line", "A line the customer kept after receipt (l_returnflag = 'A')."),
    ("Back order", "An order line that could not ship on the first planned date. The sample data does not mark back orders."),
    ("Brand", "A product brand inside a manufacturer, for example Brand#23 belongs to Manufacturer#2."),
    ("Carrier", "The transport company behind a ship mode. The sample data stores the mode only."),
    ("Close calendar", "The schedule of month-end and year-end closing tasks; see reporting_calendar.md."),
    ("Commit date", "The receipt date promised to the customer (l_commitdate)."),
    ("Container", "Packaging code of a part, such as SM CASE or JUMBO JAR."),
    ("Cost of goods sold", "Supply cost of what was sold. In this company it is SUM(ps_supplycost * l_quantity), the cost term of gross margin."),
    ("Credit hold", "A customer blocked from new orders because of an overdue balance. Not stored in the sample data."),
    ("Customer region", "The region of the customer's nation. Sales are reported by customer region (rules.md)."),
    ("Data owner", "The business role accountable for a table's definitions and quality; see access_policy.md."),
    ("Data steward", "The person who maintains definitions and answers questions about a domain."),
    ("Discount", "Price reduction on a line as a fraction of extended price (l_discount)."),
    ("Dispatch", "The moment a line leaves the warehouse (l_shipdate)."),
    ("Domestic sale", "A line where the supplier and the customer are in the same nation."),
    ("Drop shipment", "A supplier ships straight to the customer. Not distinguished in the sample data."),
    ("Extended price", "Quantity times unit price before discount and tax (l_extendedprice)."),
    ("Fiscal period", "A month of the fiscal year. P1 is the first month of the fiscal year; see reporting_calendar.md."),
    ("Fiscal quarter", "Three fiscal periods. Q1 = P1-P3."),
    ("Freight terms", "Who pays transport. FOB as a ship mode means the customer collects."),
    ("Fulfilled order", "An order whose lines have all shipped (o_orderstatus = 'F')."),
    ("Grain", "What one row of a table stands for, for example one order line."),
    ("Handling instruction", "The l_shipinstruct value, such as DELIVER IN PERSON."),
    ("Incoterms", "International trade terms. Not stored in the sample data."),
    ("Inventory snapshot", "Availability at one moment. ps_availqty is a snapshot without history."),
    ("Key account", "A sales term for large customers. Not a defined segment here; use priority accounts (rules.md) where a definition is needed."),
    ("Lead time", "Days between ordering and receiving. Split into dispatch lag and transit time in kpi_logistics.md."),
    ("Line", "One part on one order: a row of lineitem."),
    ("Line status", "O (open) or F (fulfilled) for a line (l_linestatus)."),
    ("List price", "The catalog price of a part (p_retailprice)."),
    ("Manufacturer", "The maker of a part, Manufacturer#1 to #5."),
    ("Market segment", "The customer's industry group (c_mktsegment)."),
    ("Master data", "Slow-changing reference tables: customer, supplier, part, nation, region."),
    ("Nation", "A country; 25 in the data."),
    ("Offer", "A part offered by a supplier at a supply cost: a row of partsupp."),
    ("Open order", "An order with no line shipped yet (o_orderstatus = 'O')."),
    ("Order", "One purchase by one customer: a row of orders."),
    ("Order date", "Date the order was placed (o_orderdate)."),
    ("Order priority", "The urgency the customer chose, 1-URGENT to 5-LOW. Unrelated to priority accounts."),
    ("Partly shipped order", "An order with some lines shipped and some not (o_orderstatus = 'P')."),
    ("Part", "A product in the catalog: a row of part."),
    ("Part type", "Three-word description of a part's finish, property and metal."),
    ("Price realization", "How close the selling price is to list price; see kpi_inventory.md."),
    ("Procurement", "Buying parts from suppliers."),
    ("Promise", "The commit date given to the customer."),
    ("Quantity", "Units on a line (l_quantity)."),
    ("Receipt date", "Date the customer received a line (l_receiptdate)."),
    ("Region", "A group of nations; five in the data."),
    ("Reporting currency", "The single currency all money columns are stored in."),
    ("Returned line", "A line sent back by the customer (l_returnflag = 'R')."),
    ("Ship date", "Date a line left the warehouse (l_shipdate)."),
    ("Ship mode", "Transport mode of a line (l_shipmode)."),
    ("Ship priority", "Always 0 in the sample data (o_shippriority)."),
    ("Snapshot", "A table that holds current values only, without history."),
    ("Supplier", "A company that supplies parts: a row of supplier."),
    ("Supplier region", "The region of the supplier's nation. Use it only when a question asks for the supplier's region."),
    ("Supply cost", "Cost per unit of a part from a supplier (ps_supplycost)."),
    ("Tax", "Tax rate on a line (l_tax). No revenue metric includes tax."),
    ("Unit price", "Extended price divided by quantity."),
    ("Warehouse", "Where lines ship from. Not stored in the sample data."),
]

DQ_CHECKS = [
    ("Primary keys unique", "Each table's key columns are unique.", "COUNT(*) = COUNT(DISTINCT key)", "daily", "block load"),
    ("Foreign keys resolve", "Every l_orderkey has an order, every o_custkey a customer, every l_suppkey a supplier.", "anti-join count = 0", "daily", "block load"),
    ("Partsupp pairs resolve", "Every (l_partkey, l_suppkey) has a partsupp row.", "anti-join count = 0", "daily", "block load"),
    ("Date order", "l_shipdate <= l_receiptdate for every line.", "COUNT_IF(l_shipdate > l_receiptdate) = 0", "daily", "warn"),
    ("Order date before ship", "o_orderdate <= l_shipdate for every line.", "join count of violations = 0", "daily", "warn"),
    ("Discount range", "l_discount between 0 and 0.10.", "COUNT_IF(l_discount NOT BETWEEN 0 AND 0.10) = 0", "daily", "block load"),
    ("Tax range", "l_tax between 0 and 0.08.", "COUNT_IF(l_tax NOT BETWEEN 0 AND 0.08) = 0", "daily", "warn"),
    ("Return flag domain", "l_returnflag in R, A, N.", "COUNT_IF(l_returnflag NOT IN ('R','A','N')) = 0", "daily", "block load"),
    ("Return flag cut-off", "No R or A on lines received after 1995-06-17 (a known property of the data, not an error).", "COUNT_IF(l_receiptdate > '1995-06-17' AND l_returnflag <> 'N') = 0", "weekly", "document only"),
    ("Order status consistent", "o_orderstatus agrees with the line statuses of its lines.", "custom check", "weekly", "warn"),
    ("Segment domain", "c_mktsegment in the five known segments.", "domain check", "weekly", "warn"),
    ("Ship mode domain", "l_shipmode in the seven known modes.", "domain check", "weekly", "warn"),
    ("Row counts stable", "Table row counts change by less than 1% between loads.", "compare with previous load", "daily", "warn"),
    ("Total price plausible", "o_totalprice within 1% of SUM(extended price * (1 - discount) * (1 + tax)) of its lines.", "join and compare", "monthly", "document only"),
]

ACCESS_ROLES = [
    ("analyst", "SELECT on samples.tpch", "All eight tables. No write access anywhere."),
    ("finance", "SELECT on samples.tpch, finance reporting schemas", "Revenue, margin and supply cost reporting."),
    ("procurement", "SELECT on supplier, partsupp, part, lineitem", "Supplier and offer analysis."),
    ("customer_service", "SELECT on orders, lineitem, customer (address and phone masked)", "Order tracking and delivery questions."),
    ("data_engineering", "MODIFY on staging schemas only", "Loads and quality checks. Never edits samples.tpch."),
    ("agent", "SELECT on samples.tpch through a SQL warehouse", "Automated assistants. Read-only, one SELECT per call, no DDL or DML."),
]

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def kpi_file(domain, items):
    lines = [f"# KPI catalog: {domain}", "", f"Additional {domain} KPIs used in management reporting. {LOCKED_NOTE}", ""]
    for name, definition, sql, grain, unit, owner, target, caveat, related in items:
        lines += [
            f"## {name}", "",
            f"- **Definition:** {definition}.",
            f"- **SQL:** `{sql}`",
            f"- **Grain:** one {grain}. **Unit:** {unit}.",
            f"- **Owner:** {owner}. **Target:** {target}. **Review:** monthly in the operations pack.",
            "- **Dating:** by ship date for line-level KPIs and by order date for order-level KPIs, using the fiscal "
            "year in metrics.md when a period is asked.",
            f"- **Caveat:** {caveat}",
            f"- **Related:** {related}.",
            f"- **How to read it:** compare {name.lower()} with the same fiscal period of the prior year before "
            "drawing a conclusion; month-to-month moves are noisy in the sample data. Break it down by customer "
            "region, market segment or ship mode to find where a change comes from.",
        ] + X.kpi_extra(name, sql, grain)
    return "\n".join(lines)


def dictionary_file(tables):
    lines = ["# Data dictionary", "",
             "Every column of the listed samples.tpch tables: type, meaning and typical values. "
             "Grain and joins are in schema.md. " + LOCKED_NOTE, ""]
    for t in tables:
        desc, cols = DICTIONARY[t]
        lines += [f"## {t}", "", desc, "", "| Column | Type | Meaning | Typical values |", "| --- | --- | --- | --- |"]
        lines += [f"| `{c}` | {ty} | {m} | {v} |" for c, ty, m, v in cols]
        lines += ["", f"### Usage notes for `{t}`", ""]
        for c, ty, m, v in cols:
            kind = ("key" if c.endswith("key") else "date" if ty == "DATE" else
                    "money or rate" if ty.startswith("DECIMAL") else "code or text" if ty == "STRING" else "number")
            lines.append(f"- `{t}.{c}` ({kind}): {m} Profile it with `SELECT {c}, COUNT(*) FROM samples.tpch.{t} "
                         f"GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. "
                         + ("Use it only to join; never sum or average a key. " if kind == "key" else
                            "Filter on it with a DATE literal or a whole-period expression; avoid string comparisons. "
                            if kind == "date" else
                            "Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. "
                            if kind == "money or rate" else
                            "Compare exact upper-case values; trim is not needed. " if kind == "code or text" else
                            "Whole numbers; safe to sum. ")
                         + "Owner: see org_and_ownership.md.")
        lines += ["", f"Quality notes for `{t}`: keys are never null; text columns are upper case where they hold "
                  "codes; comment columns are synthetic text and carry no business meaning. Profile a column with "
                  f"`SELECT col, COUNT(*) FROM samples.tpch.{t} GROUP BY col ORDER BY 2 DESC LIMIT 20` before "
                  "relying on its values.", ""]
    return "\n".join(lines)


def glossary_file():
    lines = ["# Business glossary", "", "Plain-language meaning of terms used across reports. " + LOCKED_NOTE, ""]
    for term, text in sorted(GLOSSARY + X.MORE_GLOSSARY):
        lines += [f"**{term}.** {text}", ""]
    return "\n".join(lines)


def quality_file():
    lines = ["# Data-quality policy", "",
             "Checks run on every load of samples.tpch copies, what each protects, and what happens when one "
             "fails. " + LOCKED_NOTE, "",
             "| Check | What it protects | Test | Frequency | On failure |", "| --- | --- | --- | --- | --- |"]
    lines += [f"| {n} | {p} | `{t}` | {f} | {a} |" for n, p, t, f, a in DQ_CHECKS]
    lines += ["", "## Runbooks", ""]
    for n, p, t, f, a in DQ_CHECKS:
        lines += [f"### {n}", "", f"Protects: {p} Runs {f}; on failure: {a}. The on-call engineer reruns the test "
                  f"`{t}` on the staged copy, finds the offending rows with the same predicate, and compares them "
                  "with the source extract. If the source is wrong, the domain owner fixes it there and the load is "
                  "repeated; nobody edits published tables by hand. The incident is logged with the rows affected "
                  "and the reports that would have been wrong.", ""]
    lines += ["", "## Severity", "",
              "- **block load:** the new data is not published; the previous good copy stays live.",
              "- **warn:** the data is published and the data owner gets a ticket within one business day.",
              "- **document only:** a known property of the data. Analysts must know it; nothing is fixed.", "",
              "## Known properties analysts must know", "",
              "- Returns are only marked for lines received up to 1995-06-17. Later lines carry N.",
              "- About a third of customers have no orders.",
              "- o_shippriority is always 0.",
              "- Comment columns are random text.", "",
              "## Escalation", "",
              "Report a suspected data problem to the data steward of the domain with the query, the expected "
              "result and the actual result. Do not patch data in a report; fix the source or document the issue.",
              ""]
    return "\n".join(lines)


def access_file():
    lines = ["# Access policy", "", "Who may read what, and how automated agents must behave. " + LOCKED_NOTE, "",
             "| Role | Grants | Purpose |", "| --- | --- | --- |"]
    lines += [f"| {r} | {g} | {p} |" for r, g, p in ACCESS_ROLES]
    lines += ["", "## Personal data", "",
              "- c_name, c_address and c_phone identify a customer. Show them only when a question asks for "
              "named customers; never export them in bulk.",
              "- Supplier names may be shown freely; they are business contacts.", "",
              "## Agent rules", "",
              "- Read-only. One SELECT per call. No temporary tables, no DDL, no DML.",
              "- Queries must finish within 60 seconds on the shared warehouse; aggregate in SQL, do not pull raw "
              "rows to aggregate elsewhere.",
              "- Log every query with the question that caused it.",
              "- When a definition is missing, say so instead of inventing one (rules.md).", "",
              "## Retention", "",
              "Query logs are kept for 90 days. Result extracts sent outside the platform must be approved by the "
              "data owner of every table they draw on.", ""]
    return "\n".join(lines)


def calendar_file():
    lines = ["# Reporting calendar", "",
             "Fiscal periods, close deadlines and recurring reports. Uses the fiscal year defined in metrics.md "
             "(read the dates there; this file only lists the periods). " + LOCKED_NOTE, "",
             "## Recurring reports", "",
             "| Report | Audience | Content | Due |", "| --- | --- | --- | --- |",
             "| Weekly flash | Sales leadership | Net revenue and order count, week to date | Monday 10:00 |",
             "| Monthly operations pack | Operations | Logistics KPIs, on-time rate, return rate | Period close + 5 business days |",
             "| Monthly finance pack | Finance | Net revenue, gross margin, supply spend | Period close + 6 business days |",
             "| Quarterly business review | Executives | All headline metrics by region group and segment | Quarter close + 15 business days |",
             "| Annual report | Board | Fiscal-year totals and trends | Fiscal year close + 40 business days |",
             "", "## Close schedule by fiscal year", ""]
    for fy in range(1993, 1999):
        lines += [f"### FY{fy}", "", "| Period | Close starts | Soft close | Hard close | Packs published |",
                  "| --- | --- | --- | --- | --- |"]
        for p in range(1, 13):
            lines.append(f"| P{p:02d} FY{fy} | business day 1 after period end | business day 3 | business day 5 | "
                         f"business day {6 if p % 3 else 15} |")
        lines.append("")
    lines += ["## Blackout rules", "",
              "- No changes to metric definitions during a hard close.",
              "- Restatements of a closed period need finance approval and a note in the next pack.", ""]
    return "\n".join(lines)


FILES = {
    "kpi_logistics.md": ("Logistics KPIs: dispatch lag, transit time, promise window, dispatch punctuality, ship-mode mix, line quantities.", lambda: kpi_file("logistics", KPIS["logistics"])),
    "kpi_supplier.md": ("Supplier KPIs: supplier counts, concentration, supply cost and spend, offers, sourcing.", lambda: kpi_file("supplier", KPIS["supplier"])),
    "kpi_inventory.md": ("Inventory and pricing KPIs: availability, coverage, containers, list price, discounts, tax.", lambda: kpi_file("inventory and pricing", KPIS["inventory"])),
    "kpi_customer.md": ("Customer KPIs: customer counts, orders per customer, balances, segment mix, order priority.", lambda: kpi_file("customer", KPIS["customer"])),
    "dictionary_sales.md": ("Column data dictionary for lineitem and orders.", lambda: dictionary_file(["lineitem", "orders"])),
    "dictionary_parties.md": ("Column data dictionary for customer, supplier, nation and region.", lambda: dictionary_file(["customer", "supplier", "nation", "region"])),
    "dictionary_products.md": ("Column data dictionary for part and partsupp.", lambda: dictionary_file(["part", "partsupp"])),
    "glossary.md": ("Business glossary: plain-language terms from account balance to warehouse.", glossary_file),
    "data_quality.md": ("Data-quality checks, severities and known data properties.", quality_file),
    "access_policy.md": ("Roles and grants, personal data, agent rules, retention.", access_file),
    "reporting_calendar.md": ("Recurring reports and the fiscal close schedule FY1993-FY1998.", calendar_file),
    "report_catalog.md": ("Standard reports: audience, measures, breakdowns, refresh.", lambda: X.reports_file(LOCKED_NOTE)),
    "geography.md": ("Nations, regions, region groups, sales offices, currency and tax notes.", lambda: X.geography_file(LOCKED_NOTE)),
    "lineage.md": ("Data pipelines: sources, schedules, load steps, owners.", lambda: X.lineage_file(LOCKED_NOTE)),
    "org_and_ownership.md": ("Domain owners, stewards, service levels, definition change process.", lambda: X.owners_file(LOCKED_NOTE)),
    "faq.md": ("Analyst FAQ: data properties and common pitfalls.", lambda: X.faq_file(LOCKED_NOTE)),
}
CORE = {
    "metrics.md": "Headline metric definitions and the time rules (ship date, fiscal year). Needed for any metric question.",
    "rules.md": "Segments (region groups, priority accounts, express shipping), output format, safety. Needed for every answer.",
    "schema.md": "Tables, grain, key columns and joins. Needed to write any query.",
}


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for name in CORE:
        shutil.copyfile(SRC / name, OUT / name)  # word for word
    for name, (_, make) in FILES.items():
        (OUT / name).write_text(make() + "\n", encoding="utf-8")
    idx = ["# Index of reference files", "",
           "Read this to pick files. Each line names a file and what it covers. The three core files answer the "
           "headline metric questions; the others hold extra KPIs, column details and policies.", "",
           "| File | Covers |", "| --- | --- |"]
    idx += [f"| {n} | {d} |" for n, d in CORE.items()]
    idx += [f"| {n} | {d} |" for n, (d, _) in FILES.items()]
    (OUT / "index.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    total = 0
    for f in sorted(OUT.glob("*.md")):
        t = len(f.read_text(encoding="utf-8")) // 4
        total += t
        print(f"{f.name:28s} ~{t:6d} tokens")
    print(f"{'TOTAL':28s} ~{total:6d} tokens (chars/4)")


if __name__ == "__main__":
    main()
