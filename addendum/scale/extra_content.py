"""More topic files for the ~40k-token reference (Addendum A). None changes a locked rule."""

NATIONS = [  # (nation, region, sales office, currency note, tax note)
    ("ALGERIA", "AFRICA", "Algiers", "DZD invoices converted at month-end rate", "VAT 19%"),
    ("ETHIOPIA", "AFRICA", "Addis Ababa", "ETB, converted monthly", "VAT 15%"),
    ("KENYA", "AFRICA", "Nairobi", "KES, converted monthly", "VAT 16%"),
    ("MOROCCO", "AFRICA", "Casablanca", "MAD, converted monthly", "VAT 20%"),
    ("MOZAMBIQUE", "AFRICA", "Maputo", "MZN, converted monthly", "VAT 16%"),
    ("ARGENTINA", "AMERICA", "Buenos Aires", "ARS, converted weekly because of inflation", "VAT 21%"),
    ("BRAZIL", "AMERICA", "Sao Paulo", "BRL, converted monthly", "ICMS varies by state"),
    ("CANADA", "AMERICA", "Toronto", "CAD, converted monthly", "GST/HST by province"),
    ("PERU", "AMERICA", "Lima", "PEN, converted monthly", "IGV 18%"),
    ("UNITED STATES", "AMERICA", "Chicago", "reporting currency", "sales tax by state"),
    ("CHINA", "ASIA", "Shanghai", "CNY, converted monthly", "VAT 13%"),
    ("INDIA", "ASIA", "Mumbai", "INR, converted monthly", "GST 18%"),
    ("INDONESIA", "ASIA", "Jakarta", "IDR, converted monthly", "VAT 11%"),
    ("JAPAN", "ASIA", "Tokyo", "JPY, converted monthly", "consumption tax 10%"),
    ("VIETNAM", "ASIA", "Ho Chi Minh City", "VND, converted monthly", "VAT 10%"),
    ("FRANCE", "EUROPE", "Paris", "EUR, converted monthly", "VAT 20%"),
    ("GERMANY", "EUROPE", "Frankfurt", "EUR, converted monthly", "VAT 19%"),
    ("ROMANIA", "EUROPE", "Bucharest", "RON, converted monthly", "VAT 19%"),
    ("RUSSIA", "EUROPE", "Moscow", "RUB, converted monthly", "VAT 20%"),
    ("UNITED KINGDOM", "EUROPE", "London", "GBP, converted monthly", "VAT 20%"),
    ("EGYPT", "MIDDLE EAST", "Cairo", "EGP, converted monthly", "VAT 14%"),
    ("IRAN", "MIDDLE EAST", "Tehran", "IRR, converted monthly", "VAT 9%"),
    ("IRAQ", "MIDDLE EAST", "Baghdad", "IQD, converted monthly", "sales tax varies"),
    ("JORDAN", "MIDDLE EAST", "Amman", "JOD, converted monthly", "GST 16%"),
    ("SAUDI ARABIA", "MIDDLE EAST", "Riyadh", "SAR, converted monthly", "VAT 15%"),
]
GROUP = {"AMERICA": "Americas", "EUROPE": "EMEA", "MIDDLE EAST": "EMEA", "AFRICA": "EMEA", "ASIA": "APAC"}

REPORTS = [  # (name, audience, purpose, measures, breakdowns, filters, refresh)
    ("Weekly sales flash", "Sales leadership", "Early read on the week", "net revenue, order count", "customer region group", "current fiscal week", "Monday 06:00"),
    ("Regional revenue review", "Regional directors", "Revenue trend per region", "net revenue, gross revenue", "region, nation", "trailing 12 fiscal periods", "monthly"),
    ("Segment scorecard", "Marketing", "Which segments grow", "net revenue, customer count", "market segment", "fiscal year to date", "monthly"),
    ("Margin bridge", "Finance", "Why margin moved", "gross margin, supply spend, net revenue", "brand, manufacturer", "fiscal quarter vs prior year", "quarterly"),
    ("Supplier performance", "Procurement", "Supplier delivery and cost", "dispatch punctuality, average supply cost", "supplier, supplier nation", "trailing 6 periods", "monthly"),
    ("Carrier review", "Carrier management", "Mode mix and transit", "transit time, mode shares", "ship mode", "trailing 6 periods", "monthly"),
    ("Delivery quality", "Customer service", "Are customers served on time", "on-time rate, late lines", "customer region group, ship mode", "fiscal period", "monthly"),
    ("Returns watch", "Quality", "Returned lines and their cost", "return rate, returned value", "part type, brand", "fiscal period", "monthly"),
    ("Pricing health", "Pricing", "Discount discipline", "average discount, discount depth, price realization", "brand, segment", "fiscal quarter", "quarterly"),
    ("Inventory coverage", "Inventory planning", "Is supply enough", "available quantity, coverage ratio", "part type, container", "snapshot", "weekly"),
    ("Priority account review", "Key account managers", "Health of priority accounts", "net revenue, orders per customer", "nation", "fiscal year to date", "monthly"),
    ("Express program", "Logistics", "Express shipping use and value", "net revenue, line count", "express vs standard", "fiscal quarter", "quarterly"),
    ("Order backlog", "Operations", "Open and partly shipped orders", "active orders, open lines", "order priority", "as of today", "daily"),
    ("Credit exposure", "Credit control", "Negative balances", "negative balance customers, average account balance", "nation, segment", "snapshot", "weekly"),
    ("Clerk productivity", "Sales operations", "Orders taken per clerk", "order count, lines per order", "clerk", "fiscal period", "monthly"),
    ("Domestic sourcing", "Procurement risk", "Local vs cross-border supply", "domestic sourcing share", "nation", "fiscal year", "yearly"),
    ("Brand league table", "Product management", "Brand ranking", "net revenue, gross margin", "brand", "fiscal year", "yearly"),
    ("Monthly finance pack", "Finance", "Close numbers", "net revenue, gross margin, supply spend", "region group, segment", "fiscal period", "monthly"),
    ("Quarterly business review", "Executives", "Headline view", "all headline metrics", "region group, segment", "fiscal quarter", "quarterly"),
    ("Annual report extract", "Board", "Year totals and trends", "net revenue, gross margin, order count", "region group", "fiscal year", "yearly"),
    ("Data quality dashboard", "Data engineering", "Check results", "check pass rate", "check, table", "last 30 loads", "daily"),
    ("Agent usage log", "Data platform", "What assistants were asked", "questions, queries, failures", "agent, user", "last 30 days", "daily"),
]

PIPELINES = [  # (name, source, target, schedule, steps, owner)
    ("orders_ingest", "ERP order export (nightly file)", "orders, lineitem", "daily 01:00",
     ["land the file in the raw volume", "validate row counts against the control file",
      "deduplicate on o_orderkey and (l_orderkey, l_linenumber)", "run the block-load quality checks",
      "publish by swapping the table version"], "Data engineering"),
    ("customer_master", "CRM customer extract", "customer", "daily 02:00",
     ["land the extract", "standardize segment codes to upper case", "mask address and phone in the analyst view",
      "run key and domain checks", "publish"], "Sales operations"),
    ("supplier_master", "Procurement system", "supplier, partsupp", "daily 02:30",
     ["land the extract", "check every partsupp pair has a supplier and a part", "publish"], "Procurement"),
    ("product_catalog", "PIM catalog export", "part", "weekly Sunday 03:00",
     ["land the export", "validate brand belongs to manufacturer", "publish"], "Product management"),
    ("geography", "Static reference file", "nation, region", "on change only",
     ["review by data owner", "load", "publish"], "Data platform"),
    ("returns_feed", "Warehouse returns system", "lineitem.l_returnflag", "daily 01:30",
     ["match returns to lines", "set R or A", "lines not yet decided keep N"], "Quality"),
]

OWNERS = [  # (domain, tables, owner, steward, SLA)
    ("Sales", "orders, lineitem", "VP Sales Operations", "Sales data steward", "data by 06:00 local, 99% of days"),
    ("Customer", "customer", "Head of CRM", "Customer data steward", "data by 06:00, 99% of days"),
    ("Procurement", "supplier, partsupp", "Chief Procurement Officer", "Procurement data steward", "data by 07:00, 98% of days"),
    ("Product", "part", "Head of Product Management", "Catalog steward", "weekly by Monday 06:00"),
    ("Reference", "nation, region", "Data platform lead", "Platform steward", "on change"),
    ("Metrics", "metrics.md, rules.md", "Finance controller", "Metrics steward", "changes only outside hard close"),
]

FAQ = [
    ("Why do return rates drop to zero in later years?",
     "The source marks lines as returned (R) or accepted (A) only up to receipt date 1995-06-17. Later lines carry N "
     "(not yet decided). A return rate over a period after that date is therefore not comparable with earlier "
     "periods. This is a property of the data, documented in data_quality.md."),
    ("Is o_totalprice the order's revenue?",
     "No. It is a stored order total that includes tax and ignores returns. Revenue "
     "metrics are defined in metrics.md from lineitem."),
    ("Which date should I use?",
     "metrics.md sets the dating rules. This FAQ does not repeat them; read the Time section there."),
    ("Why are there customers without orders?",
     "About a third of customer keys never appear in orders. This is by design in the sample data."),
    ("Can I join part directly to supplier?",
     "Only through partsupp, which holds the offers. A part has four suppliers in the sample data."),
    ("How do I find a supplier's nation?",
     "supplier.s_nationkey joins nation.n_nationkey. Sales are reported by the customer's nation unless a question "
     "asks for the supplier (rules.md)."),
    ("What does order status P mean?",
     "Partly shipped: some lines are fulfilled and some are open."),
    ("Why does a nation appear in two region lists?",
     "It does not. Each nation belongs to exactly one region; see geography.md."),
    ("Are amounts in one currency?",
     "Yes. All money columns are stored in the reporting currency; conversion happens before load."),
    ("How do I count orders correctly when joining lineitem?",
     "Count distinct order keys; a join to lineitem repeats each order once per line."),
    ("What is the difference between order priority and priority accounts?",
     "Order priority (o_orderpriority) is the urgency on one order. Priority accounts are a customer group defined "
     "in rules.md. They are unrelated."),
    ("What is the difference between dispatch punctuality and the on-time rate?",
     "Dispatch punctuality compares ship date with commit date and measures the warehouse. The on-time rate in "
     "metrics.md is about receipt by the customer. Use the on-time rate for delivery questions."),
    ("Can an agent create a temporary table?",
     "No. Agents run one read-only SELECT per call (access_policy.md)."),
    ("Where do brand and manufacturer come from?",
     "From the product catalog; a brand number's first digit is its manufacturer."),
    ("Why does my top-N list change between runs?",
     "Ties. rules.md says how to break them."),
]

MORE_GLOSSARY = [
    ("Accrual", "Recognizing revenue or cost in the period it relates to. All metrics here are on a ship-date basis as metrics.md states."),
    ("Annual run rate", "A period value scaled to a year. Not a defined metric here; state the method when you use it."),
    ("Audit trail", "The record of who changed a definition or a dataset and when."),
    ("Backlog", "Ordered but not yet shipped work; see active orders in metrics.md."),
    ("Basket", "The set of parts on one order."),
    ("Benchmark period", "The period a KPI is compared against, usually the same fiscal period a year earlier."),
    ("Business day", "Monday to Friday excluding company holidays; used in the close calendar."),
    ("Cancellation", "An order withdrawn before shipping. Not present in the sample data."),
    ("Channel", "How an order reached the company. Not stored in the sample data."),
    ("Churned customer", "A customer with orders in an earlier period and none in a later one. Not a defined metric; define the periods when used."),
    ("Cohort", "Customers grouped by the period of their first order."),
    ("Consignment", "Stock held at a customer site but owned by the company. Not present in the sample data."),
    ("Contribution", "Revenue minus variable cost. In this company use gross margin as defined in metrics.md."),
    ("Control file", "A small file sent with each extract holding its expected row count."),
    ("Cross-border sale", "A line where supplier and customer are in different nations."),
    ("Cut-off date", "The date after which a data property changes, for example the returns cut-off of 1995-06-17."),
    ("Data contract", "The agreed schema and quality checks of a feed."),
    ("Dimension", "A table or column used to break a metric down, such as region or segment."),
    ("Exception report", "A report listing only rows that break a rule."),
    ("Fact", "A table of events with measures, such as lineitem."),
    ("Forecast", "A projection of a metric. Forecasts are not stored in samples.tpch."),
    ("Hard close", "The point after which a period's numbers are final."),
    ("Headline metric", "A metric defined in metrics.md."),
    ("Invoice", "The bill for an order. Not stored in the sample data."),
    ("Landed cost", "Supply cost plus freight and duties. Not available; use supply cost."),
    ("Lane", "A transport route between two locations."),
    ("Mix effect", "Change in a total caused by a shift in the share of its parts."),
    ("Outlier", "A value far from the rest; investigate before excluding."),
    ("Pack", "A recurring set of reports published together."),
    ("Prior year", "The same fiscal period one fiscal year earlier."),
    ("Purchase order", "The company's order to a supplier. Not stored in the sample data."),
    ("Reconciliation", "Checking that two sources agree, for example order totals against line sums."),
    ("Restatement", "Changing a closed period's numbers; needs finance approval."),
    ("Run rate", "See annual run rate."),
    ("Seasonality", "Repeating patterns within a year."),
    ("Service level", "A promised standard, such as data arriving by 06:00."),
    ("Soft close", "A preliminary close before final adjustments."),
    ("Source of truth", "The single place a definition or a value is maintained. For metrics: metrics.md and rules.md."),
    ("Spend", "Money paid to suppliers; see supply spend in kpi_supplier.md."),
    ("Steward", "See data steward."),
    ("Surrogate key", "A meaningless numeric key, such as c_custkey."),
    ("Trend", "Direction of a metric over consecutive periods."),
    ("Variance", "Difference between actual and a comparison value."),
    ("Volume", "Quantity shipped, in units."),
    ("Week to date", "From the start of the current week to today."),
    ("Year over year", "Compared with the same period one fiscal year earlier."),
]


def kpi_extra(name, sql, grain):
    """Extra paragraphs per KPI: breakdown query shape and lineage."""
    return [
        f"- **Breakdown query shape:** `SELECT <dimension>, {sql} AS kpi FROM samples.tpch.<{grain} table and joins> "
        "WHERE <period filter> GROUP BY 1 ORDER BY 1`. Add joins only for the dimension you need.",
        f"- **Lineage:** computed from the published samples.tpch tables; refreshed after the nightly load. "
        f"Do not compute {name.lower()} from extracts outside the platform.",
        "- **Common questions:** trend by fiscal period, split by region group or segment, top and bottom "
        "contributors. Always state the period and the population counted.",
        "",
    ]


def geography_file(locked_note):
    lines = ["# Geography reference", "",
             "Nations, their region and the sales office that covers them. Region groups follow rules.md. " + locked_note,
             "", "| Nation | Region | Region group (rules.md) | Sales office | Currency handling | Tax regime |",
             "| --- | --- | --- | --- | --- | --- |"]
    lines += [f"| {n} | {r} | {GROUP[r]} | {o} | {c} | {t} |" for n, r, o, c, t in NATIONS]
    lines += ["", "## Notes", "",
              "- Nation and region names are upper case in the data.",
              "- Currency handling and tax regime describe the source systems; all stored amounts are already in the "
              "reporting currency and no metric includes tax.",
              "- Sales offices are an organizational grouping only; they are not stored in the tables and are not a "
              "reporting dimension in metrics.md.", ""]
    return "\n".join(lines)


def reports_file(locked_note):
    lines = ["# Report catalog", "", "Standard reports, who uses them and what they show. " + locked_note, ""]
    for name, aud, purpose, measures, dims, filt, refresh in REPORTS:
        lines += [f"## {name}", "",
                  f"- **Audience:** {aud}. **Purpose:** {purpose}.",
                  f"- **Measures:** {measures}. **Breakdowns:** {dims}.",
                  f"- **Default filter:** {filt}. **Refresh:** {refresh}.",
                  "- **Layout:** headline tiles first, then a trend by fiscal period, then a table by the breakdown.",
                  "- **Sign-off:** the owner of each measure's domain (org_and_ownership.md).",
                  f"- **Questions it answers:** how {measures.split(',')[0]} moved against the prior year; which "
                  f"{dims.split(',')[0]} drove the change; whether the move is broad or concentrated.",
                  "- **Known limits:** built only from samples.tpch; no forecast, budget or currency detail.", ""]
    return "\n".join(lines)


def lineage_file(locked_note):
    lines = ["# Data lineage and pipelines", "", "How each table is loaded. " + locked_note, ""]
    for name, src, tgt, sched, steps, owner in PIPELINES:
        lines += [f"## {name}", "", f"- **Source:** {src}.", f"- **Target:** {tgt}.",
                  f"- **Schedule:** {sched}. **Owner:** {owner}.", "- **Steps:**"]
        lines += [f"  {i}. {s}" for i, s in enumerate(steps, 1)]
        lines += ["- **On failure:** the previous published version stays live; the owner is paged.", ""]
    return "\n".join(lines)


def owners_file(locked_note):
    lines = ["# Organization and ownership", "", "Who owns each domain and how to raise issues. " + locked_note, "",
             "| Domain | Tables or files | Owner | Steward | Service level |", "| --- | --- | --- | --- | --- |"]
    lines += [f"| {d} | {t} | {o} | {s} | {sla} |" for d, t, o, s, sla in OWNERS]
    lines += ["", "## Change process for definitions", "",
              "1. Raise a request with the metrics steward, with the reason and the reports affected.",
              "2. The finance controller approves outside a hard close.",
              "3. The steward edits the single source file and records the change.",
              "4. Dependent agents and dashboards pick up the change from that file; nothing else is edited by hand.",
              "", "## Escalation", "",
              "Data late: the domain owner. Definition unclear: the metrics steward. Access: the platform lead.", ""]
    return "\n".join(lines)


def faq_file(locked_note):
    lines = ["# Analyst FAQ", "", "Questions analysts often ask about the data. " + locked_note, ""]
    for q, a in FAQ:
        lines += [f"## {q}", "", a, ""]
    return "\n".join(lines)
