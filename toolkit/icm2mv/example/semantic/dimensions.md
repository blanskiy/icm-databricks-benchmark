# Dimensions

Business groupings. Every column is written as `table.column`.
A dimension goes into every metric view that can reach all the tables it uses.

| Dimension | SQL | Definition |
| --- | --- | --- |
| fiscal_year | `YEAR(ADD_MONTHS(lineitem.l_shipdate, 11))` | Fiscal year N runs 1 Feb of N-1 to 31 Jan of N, by ship date. "Year" means fiscal year. |
| region_group | `CASE WHEN region.r_name = 'AMERICA' THEN 'Americas' WHEN region.r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA') THEN 'EMEA' WHEN region.r_name = 'ASIA' THEN 'APAC' END` | Sales region group of the customer. |
| shipping_class | `CASE WHEN lineitem.l_shipmode IN ('AIR', 'REG AIR') THEN 'express' ELSE 'standard' END` | Express = AIR or REG AIR. |
| priority_account | `customer.c_acctbal > 5000 AND customer.c_mktsegment IN ('BUILDING', 'MACHINERY')` | Customers with balance over 5,000 in BUILDING or MACHINERY. |
