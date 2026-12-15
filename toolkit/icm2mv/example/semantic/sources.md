# Sources

Source schema: `samples.tpch`

Columns are written as `table.column`. The Columns list becomes plain dimensions.

| Table | Grain | Key | Columns |
| --- | --- | --- | --- |
| lineitem | One line of an order | l_orderkey, l_linenumber | l_shipdate, l_commitdate, l_receiptdate, l_shipmode, l_returnflag |
| orders | One order | o_orderkey | o_orderkey, o_orderdate, o_orderstatus, o_orderpriority |
| customer | One customer | c_custkey | c_custkey, c_name, c_mktsegment, c_acctbal |
| nation | One country | n_nationkey | n_nationkey, n_name |
| region | One region | r_regionkey | r_name |
| supplier | One supplier | s_suppkey | s_name |
| partsupp | One part from one supplier | ps_partkey, ps_suppkey | |
| part | One part | p_partkey | p_name, p_brand, p_type |

## Joins

Every join is many-to-one: many rows of From match one row of To.
If two paths reach the same table, the first one listed wins.
Here the nation and region come through the customer, because a sale's region is the customer's region.

| From | To | On |
| --- | --- | --- |
| lineitem | orders | lineitem.l_orderkey = orders.o_orderkey |
| orders | customer | orders.o_custkey = customer.c_custkey |
| customer | nation | customer.c_nationkey = nation.n_nationkey |
| nation | region | nation.n_regionkey = region.r_regionkey |
| lineitem | supplier | lineitem.l_suppkey = supplier.s_suppkey |
| lineitem | partsupp | lineitem.l_partkey = partsupp.ps_partkey AND lineitem.l_suppkey = partsupp.ps_suppkey |
| lineitem | part | lineitem.l_partkey = part.p_partkey |
