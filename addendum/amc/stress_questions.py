"""Addendum D stress scenario: 20 questions asked after note 300 and note 600.

Loaded by questions.py when AMC_SCENARIO=stress. Every rule in stress_timeline.py is used by at
least one question. Questions s09, s11, s14 and s04 depend only on rules set early (notes 35 to
130) and never changed: they test whether a memory still holds an old fact after many roll-ups.
"""

from addendum.amc.sql import (
    J_CUST,
    J_REGION,
    NET,
    L,
    express,
    fy,
    late,
    money,
    net_filter,
    priority,
    q,
)

DATA_DIR = "data_stress"
SNAPSHOTS = [300, 600]


def rate(s, expr):
    return f"ROUND({expr}, {s['rate_decimals']})"


def core(s):
    return f"n.n_name IN ({q(s['core_markets'])})"


J_NATION = J_CUST + " JOIN samples.tpch.nation n ON c.c_nationkey = n.n_nationkey"
O = "samples.tpch.orders o"
J_PART = "JOIN samples.tpch.part p ON l.l_partkey = p.p_partkey"

TEMPLATES = [
    ("s01", "What was net revenue in fiscal year 1995? Return net_revenue.",
     ["fy_offset", "net_excludes_returns", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} WHERE {net_filter(s)} AND {fy(s, 1995)}"),
    ("s02", "How many express lines shipped in fiscal year 1996? Return express_lines.",
     ["express", "fy_offset"],
     lambda s: f"SELECT COUNT(*) AS express_lines FROM {L} WHERE {express(s)} AND {fy(s, 1996)}"),
    ("s03", "How many priority accounts are there? Return priority_accounts.",
     ["priority_bal", "priority_segments"],
     lambda s: f"SELECT COUNT(*) AS priority_accounts FROM samples.tpch.customer c WHERE {priority(s)}"),
    ("s04", "What was gross revenue from EMEA customers in calendar year 1997? Return gross_revenue.",
     ["emea", "money_decimals"],
     lambda s: f"SELECT {money(s, 'SUM(l.l_extendedprice)')} AS gross_revenue FROM {L} {J_REGION} "
               f"WHERE r.r_name IN ({q(s['emea'])}) AND YEAR(l.l_shipdate) = 1997"),
    ("s05", "How many late lines shipped in fiscal year 1995? Return late_lines.",
     ["late_grace_days", "fy_offset"],
     lambda s: f"SELECT COUNT(*) AS late_lines FROM {L} WHERE {late(s)} AND {fy(s, 1995)}"),
    ("s06", "What was the on-time rate in calendar year 1996? Return on_time_rate.",
     ["late_grace_days", "rate_decimals"],
     lambda s: f"SELECT {rate(s, f'1 - COUNT_IF({late(s)}) / COUNT(*)')} AS on_time_rate "
               f"FROM {L} WHERE YEAR(l.l_shipdate) = 1996"),
    ("s07", "How many large orders were placed in calendar year 1995? Return large_orders.",
     ["large_order"],
     lambda s: f"SELECT COUNT(*) AS large_orders FROM {O} "
               f"WHERE o.o_totalprice > {s['large_order']} AND YEAR(o.o_orderdate) = 1995"),
    ("s08", "How many bulk lines shipped in calendar year 1996? Return bulk_lines.",
     ["bulk_qty"],
     lambda s: f"SELECT COUNT(*) AS bulk_lines FROM {L} "
               f"WHERE l.l_quantity >= {s['bulk_qty']} AND YEAR(l.l_shipdate) = 1996"),
    ("s09", "How many discounted lines shipped in calendar year 1997? Return discounted_lines.",
     ["discounted"],
     lambda s: f"SELECT COUNT(*) AS discounted_lines FROM {L} "
               f"WHERE l.l_discount >= {s['discounted']} AND YEAR(l.l_shipdate) = 1997"),
    ("s10", "What was net revenue from core markets in calendar year 1995? Return net_revenue.",
     ["core_markets", "net_excludes_returns", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} {J_NATION} "
               f"WHERE {core(s)} AND {net_filter(s)} AND YEAR(l.l_shipdate) = 1995"),
    ("s11", "How many urgent orders were placed in calendar year 1996? Return urgent_orders.",
     ["urgent"],
     lambda s: f"SELECT COUNT(*) AS urgent_orders FROM {O} "
               f"WHERE o.o_orderpriority IN ({q(s['urgent'])}) AND YEAR(o.o_orderdate) = 1996"),
    ("s12", "How many lines of small parts shipped in calendar year 1996? Return small_part_lines.",
     ["small_size"],
     lambda s: f"SELECT COUNT(*) AS small_part_lines FROM {L} {J_PART} "
               f"WHERE p.p_size <= {s['small_size']} AND YEAR(l.l_shipdate) = 1996"),
    ("s13", "What was gross revenue from premium brands in calendar year 1995? Return gross_revenue.",
     ["premium_brands", "money_decimals"],
     lambda s: f"SELECT {money(s, 'SUM(l.l_extendedprice)')} AS gross_revenue FROM {L} {J_PART} "
               f"WHERE p.p_brand IN ({q(s['premium_brands'])}) AND YEAR(l.l_shipdate) = 1995"),
    ("s14", "How many VIP customers are there? Return vip_customers.",
     ["vip_bal"],
     lambda s: "SELECT COUNT(*) AS vip_customers FROM samples.tpch.customer c "
               f"WHERE c.c_mktsegment = 'HOUSEHOLD' AND c.c_acctbal > {s['vip_bal']}"),
    ("s15", "What was the return rate in fiscal year 1995? Return return_rate.",
     ["fy_offset", "rate_decimals"],
     lambda s: f"SELECT {rate(s, 'COUNT_IF(l.l_returnflag = ' + chr(39) + 'R' + chr(39) + ') / COUNT(*)')} "
               f"AS return_rate FROM {L} WHERE {fy(s, 1995)}"),
    ("s16", "What share of lines shipped in calendar year 1996 used express shipping? "
            "Return express_share.",
     ["express", "rate_decimals"],
     lambda s: f"SELECT {rate(s, f'COUNT_IF({express(s)}) / COUNT(*)')} AS express_share "
               f"FROM {L} WHERE YEAR(l.l_shipdate) = 1996"),
    ("s17", "What was net revenue from priority accounts in fiscal year 1995? Return net_revenue.",
     ["priority_bal", "priority_segments", "net_excludes_returns", "fy_offset", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} {J_CUST} "
               f"WHERE {priority(s)} AND {net_filter(s)} AND {fy(s, 1995)}"),
    ("s18", "How many large urgent orders were placed in calendar year 1996? Return order_count.",
     ["large_order", "urgent"],
     lambda s: f"SELECT COUNT(*) AS order_count FROM {O} WHERE o.o_totalprice > {s['large_order']} "
               f"AND o.o_orderpriority IN ({q(s['urgent'])}) AND YEAR(o.o_orderdate) = 1996"),
    ("s19", "What was net revenue from bulk lines to core markets in calendar year 1996? "
            "Return net_revenue.",
     ["bulk_qty", "core_markets", "net_excludes_returns", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} {J_NATION} "
               f"WHERE l.l_quantity >= {s['bulk_qty']} AND {core(s)} AND {net_filter(s)} "
               f"AND YEAR(l.l_shipdate) = 1996"),
    ("s20", "How many late lines did VIP customers have in calendar year 1997? Return late_lines.",
     ["vip_bal", "late_grace_days"],
     lambda s: f"SELECT COUNT(*) AS late_lines FROM {L} {J_CUST} "
               f"WHERE c.c_mktsegment = 'HOUSEHOLD' AND c.c_acctbal > {s['vip_bal']} "
               f"AND {late(s)} AND YEAR(l.l_shipdate) = 1997"),
]
