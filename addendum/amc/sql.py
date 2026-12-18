"""SQL pieces for the AMC addendum questions: one function per business rule."""

L = "samples.tpch.lineitem l"
J_CUST = ("JOIN samples.tpch.orders o ON l.l_orderkey = o.o_orderkey "
          "JOIN samples.tpch.customer c ON o.o_custkey = c.c_custkey")
J_REGION = (J_CUST + " JOIN samples.tpch.nation n ON c.c_nationkey = n.n_nationkey "
            "JOIN samples.tpch.region r ON n.n_regionkey = r.r_regionkey")


def q(items):
    return ", ".join(f"'{x}'" for x in items)


def fy(s, year):
    return f"YEAR(ADD_MONTHS(l.l_shipdate, {s['fy_offset']})) = {year}"


def net_filter(s):
    return "l.l_returnflag <> 'R'" if s["net_excludes_returns"] else "TRUE"


def money(s, expr):
    return f"ROUND({expr}, {s['money_decimals']})"


def express(s):
    return f"l.l_shipmode IN ({q(s['express'])})"


def priority(s):
    return f"c.c_acctbal > {s['priority_bal']} AND c.c_mktsegment IN ({q(s['priority_segments'])})"


def late(s):
    if s["late_grace_days"]:
        return f"l.l_receiptdate > DATE_ADD(l.l_commitdate, {s['late_grace_days']})"
    return "l.l_receiptdate > l.l_commitdate"


def region_group(s):
    africa = ("WHEN r.r_name = 'AFRICA' THEN 'Africa' " if "AFRICA" not in s["emea"] else "")
    return ("CASE WHEN r.r_name = 'AMERICA' THEN 'Americas' "
            f"WHEN r.r_name IN ({q(s['emea'])}) THEN 'EMEA' "
            "WHEN r.r_name = 'ASIA' THEN 'APAC' " + africa + "END")


NET = "SUM(l.l_extendedprice * (1 - l.l_discount))"
