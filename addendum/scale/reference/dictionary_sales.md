# Data dictionary

Every column of the listed samples.tpch tables: type, meaning and typical values. Grain and joins are in schema.md. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## lineitem

One line of an order. The largest table, about 6 million rows at scale factor 1.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `l_orderkey` | BIGINT | Order the line belongs to; joins orders.o_orderkey. | 1, 2, 3 ... 6,000,000 (sparse) |
| `l_partkey` | BIGINT | Part sold; joins part.p_partkey and, with l_suppkey, partsupp. | 1-200,000 |
| `l_suppkey` | BIGINT | Supplier that fulfilled the line; joins supplier.s_suppkey. | 1-10,000 |
| `l_linenumber` | INT | Line number within the order, starting at 1. | 1-7 |
| `l_quantity` | DECIMAL(18,2) | Units sold on the line. | 1-50 |
| `l_extendedprice` | DECIMAL(18,2) | Quantity times the part's price, before discount and tax. | 900-105,000 |
| `l_discount` | DECIMAL(18,2) | Discount as a fraction of the extended price. | 0.00-0.10 |
| `l_tax` | DECIMAL(18,2) | Tax as a fraction of the discounted price. | 0.00-0.08 |
| `l_returnflag` | STRING | R = returned, A = accepted, N = not yet decided. Only lines received up to 1995-06-17 carry R or A. | R, A, N |
| `l_linestatus` | STRING | O = open (shipped after the cut-off date), F = fulfilled. | O, F |
| `l_shipdate` | DATE | Date the line left the warehouse. The date for revenue, margin, late and return metrics. | 1992-01-02 to 1998-12-01 |
| `l_commitdate` | DATE | Date promised to the customer for receipt. | 1992-01-31 to 1998-10-31 |
| `l_receiptdate` | DATE | Date the customer received the line. | 1992-01-03 to 1998-12-31 |
| `l_shipinstruct` | STRING | Handling instruction. | DELIVER IN PERSON, COLLECT COD, NONE, TAKE BACK RETURN |
| `l_shipmode` | STRING | Transport mode. | AIR, REG AIR, MAIL, SHIP, TRUCK, RAIL, FOB |
| `l_comment` | STRING | Free text. Not used in any metric. | random words |

### Usage notes for `lineitem`

- `lineitem.l_orderkey` (key): Order the line belongs to; joins orders.o_orderkey. Profile it with `SELECT l_orderkey, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `lineitem.l_partkey` (key): Part sold; joins part.p_partkey and, with l_suppkey, partsupp. Profile it with `SELECT l_partkey, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `lineitem.l_suppkey` (key): Supplier that fulfilled the line; joins supplier.s_suppkey. Profile it with `SELECT l_suppkey, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `lineitem.l_linenumber` (number): Line number within the order, starting at 1. Profile it with `SELECT l_linenumber, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Whole numbers; safe to sum. Owner: see org_and_ownership.md.
- `lineitem.l_quantity` (money or rate): Units sold on the line. Profile it with `SELECT l_quantity, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `lineitem.l_extendedprice` (money or rate): Quantity times the part's price, before discount and tax. Profile it with `SELECT l_extendedprice, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `lineitem.l_discount` (money or rate): Discount as a fraction of the extended price. Profile it with `SELECT l_discount, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `lineitem.l_tax` (money or rate): Tax as a fraction of the discounted price. Profile it with `SELECT l_tax, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `lineitem.l_returnflag` (code or text): R = returned, A = accepted, N = not yet decided. Only lines received up to 1995-06-17 carry R or A. Profile it with `SELECT l_returnflag, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `lineitem.l_linestatus` (code or text): O = open (shipped after the cut-off date), F = fulfilled. Profile it with `SELECT l_linestatus, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `lineitem.l_shipdate` (date): Date the line left the warehouse. The date for revenue, margin, late and return metrics. Profile it with `SELECT l_shipdate, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Filter on it with a DATE literal or a whole-period expression; avoid string comparisons. Owner: see org_and_ownership.md.
- `lineitem.l_commitdate` (date): Date promised to the customer for receipt. Profile it with `SELECT l_commitdate, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Filter on it with a DATE literal or a whole-period expression; avoid string comparisons. Owner: see org_and_ownership.md.
- `lineitem.l_receiptdate` (date): Date the customer received the line. Profile it with `SELECT l_receiptdate, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Filter on it with a DATE literal or a whole-period expression; avoid string comparisons. Owner: see org_and_ownership.md.
- `lineitem.l_shipinstruct` (code or text): Handling instruction. Profile it with `SELECT l_shipinstruct, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `lineitem.l_shipmode` (code or text): Transport mode. Profile it with `SELECT l_shipmode, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `lineitem.l_comment` (code or text): Free text. Not used in any metric. Profile it with `SELECT l_comment, COUNT(*) FROM samples.tpch.lineitem GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `lineitem`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.lineitem GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

## orders

One order placed by one customer.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `o_orderkey` | BIGINT | Order key; primary key. | 1-6,000,000 (sparse) |
| `o_custkey` | BIGINT | Customer who placed the order; joins customer.c_custkey. | 1-150,000 |
| `o_orderstatus` | STRING | F = all lines fulfilled, O = all lines open, P = partly shipped. | F, O, P |
| `o_totalprice` | DECIMAL(18,2) | Stored order total including tax, before returns. Not a revenue metric. | 800-560,000 |
| `o_orderdate` | DATE | Date the order was placed. The date for 'orders placed' questions. | 1992-01-01 to 1998-08-02 |
| `o_orderpriority` | STRING | Order urgency chosen by the customer. | 1-URGENT, 2-HIGH, 3-MEDIUM, 4-NOT SPECIFIED, 5-LOW |
| `o_clerk` | STRING | Clerk who took the order. | Clerk#000000001 ... |
| `o_shippriority` | INT | Always 0 in the sample data. | 0 |
| `o_comment` | STRING | Free text. | random words |

### Usage notes for `orders`

- `orders.o_orderkey` (key): Order key; primary key. Profile it with `SELECT o_orderkey, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `orders.o_custkey` (key): Customer who placed the order; joins customer.c_custkey. Profile it with `SELECT o_custkey, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `orders.o_orderstatus` (code or text): F = all lines fulfilled, O = all lines open, P = partly shipped. Profile it with `SELECT o_orderstatus, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `orders.o_totalprice` (money or rate): Stored order total including tax, before returns. Not a revenue metric. Profile it with `SELECT o_totalprice, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `orders.o_orderdate` (date): Date the order was placed. The date for 'orders placed' questions. Profile it with `SELECT o_orderdate, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Filter on it with a DATE literal or a whole-period expression; avoid string comparisons. Owner: see org_and_ownership.md.
- `orders.o_orderpriority` (code or text): Order urgency chosen by the customer. Profile it with `SELECT o_orderpriority, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `orders.o_clerk` (code or text): Clerk who took the order. Profile it with `SELECT o_clerk, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `orders.o_shippriority` (number): Always 0 in the sample data. Profile it with `SELECT o_shippriority, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Whole numbers; safe to sum. Owner: see org_and_ownership.md.
- `orders.o_comment` (code or text): Free text. Profile it with `SELECT o_comment, COUNT(*) FROM samples.tpch.orders GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `orders`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.orders GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

