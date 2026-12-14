# Schema: samples.tpch

OWNERS: data platform lead

| Table | Grain | Key columns | Useful columns |
| --- | --- | --- | --- |
| `lineitem` | One line of an order | `l_orderkey`, `l_linenumber` | `l_partkey`, `l_suppkey`, `l_quantity`, `l_extendedprice`, `l_discount`, `l_returnflag`, `l_shipdate`, `l_commitdate`, `l_receiptdate`, `l_shipmode` |
| `orders` | One order | `o_orderkey` | `o_custkey`, `o_orderstatus`, `o_totalprice`, `o_orderdate`, `o_orderpriority` |
| `customer` | One customer | `c_custkey` | `c_name`, `c_nationkey`, `c_acctbal`, `c_mktsegment` |
| `supplier` | One supplier | `s_suppkey` | `s_name`, `s_nationkey` |
| `part` | One part | `p_partkey` | `p_name`, `p_brand`, `p_type`, `p_size` |
| `partsupp` | One part from one supplier | `ps_partkey`, `ps_suppkey` | `ps_supplycost`, `ps_availqty` |
| `nation` | One country | `n_nationkey` | `n_name`, `n_regionkey` |
| `region` | One region | `r_regionkey` | `r_name` |

## Joins
- `lineitem.l_orderkey = orders.o_orderkey`
- `orders.o_custkey = customer.c_custkey`
- `customer.c_nationkey = nation.n_nationkey`, `nation.n_regionkey = region.r_regionkey`
- `lineitem.l_suppkey = supplier.s_suppkey`
- `lineitem.l_partkey = partsupp.ps_partkey AND lineitem.l_suppkey = partsupp.ps_suppkey`
- `lineitem.l_partkey = part.p_partkey`

Data covers ship dates from 1992 to 1998.
