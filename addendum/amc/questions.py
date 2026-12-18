"""Addendum D (AMC): 20 questions asked at four points as the notes folder grows.

The same 20 questions are asked after note 25, 50, 100 and 200. The right SQL changes as the
rules change, so each (snapshot, question) pair has its own gold SQL, built from the rule state
in timeline.py. Each pair also gets "stale" SQL: the same question under every older value of
each rule it uses. An answer that matches a stale result and not the gold is a stale error.

    python -m addendum.amc.questions   # writes addendum/amc/data/questions.jsonl
"""

import json
from pathlib import Path

from addendum.amc.timeline import BASE, history, state_at

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
SNAPSHOTS = [25, 50, 100, 200]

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

# id, question, rules it depends on, SQL builder
TEMPLATES = [
    ("q01", "What was net revenue in fiscal year 1994? Return net_revenue.",
     ["fy_offset", "net_excludes_returns", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} WHERE {net_filter(s)} AND {fy(s, 1994)}"),
    ("q02", "What was net revenue in fiscal year 1995? Return net_revenue.",
     ["fy_offset", "net_excludes_returns", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} WHERE {net_filter(s)} AND {fy(s, 1995)}"),
    ("q03", "How many express lines shipped in fiscal year 1995? Return express_lines.",
     ["express", "fy_offset"],
     lambda s: f"SELECT COUNT(*) AS express_lines FROM {L} WHERE {express(s)} AND {fy(s, 1995)}"),
    ("q04", "How many express lines shipped in fiscal year 1996? Return express_lines.",
     ["express", "fy_offset"],
     lambda s: f"SELECT COUNT(*) AS express_lines FROM {L} WHERE {express(s)} AND {fy(s, 1996)}"),
    ("q05", "What was net revenue from priority accounts in fiscal year 1995? Return net_revenue.",
     ["priority_bal", "priority_segments", "net_excludes_returns", "fy_offset", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} {J_CUST} "
               f"WHERE {priority(s)} AND {net_filter(s)} AND {fy(s, 1995)}"),
    ("q06", "How many priority accounts are there? Return priority_accounts.",
     ["priority_bal", "priority_segments"],
     lambda s: f"SELECT COUNT(*) AS priority_accounts FROM samples.tpch.customer c WHERE {priority(s)}"),
    ("q07", "What was EMEA net revenue in fiscal year 1994? Return net_revenue.",
     ["emea", "net_excludes_returns", "fy_offset", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} {J_REGION} "
               f"WHERE r.r_name IN ({q(s['emea'])}) AND {net_filter(s)} AND {fy(s, 1994)}"),
    ("q08", "What was gross revenue from EMEA customers in calendar year 1997? Return gross_revenue.",
     ["emea", "money_decimals"],
     lambda s: f"SELECT {money(s, 'SUM(l.l_extendedprice)')} AS gross_revenue FROM {L} {J_REGION} "
               f"WHERE r.r_name IN ({q(s['emea'])}) AND YEAR(l.l_shipdate) = 1997"),
    ("q09", "Show net revenue by region group in fiscal year 1995. Return region_group and net_revenue.",
     ["emea", "net_excludes_returns", "fy_offset", "money_decimals"],
     lambda s: f"SELECT {region_group(s)} AS region_group, {money(s, NET)} AS net_revenue "
               f"FROM {L} {J_REGION} WHERE {net_filter(s)} AND {fy(s, 1995)} GROUP BY 1"),
    ("q10", "How many late lines shipped in fiscal year 1995? Return late_lines.",
     ["late_grace_days", "fy_offset"],
     lambda s: f"SELECT COUNT(*) AS late_lines FROM {L} WHERE {late(s)} AND {fy(s, 1995)}"),
    ("q11", "What was the on-time rate in calendar year 1996? Return on_time_rate.",
     ["late_grace_days"],
     lambda s: f"SELECT ROUND(1 - COUNT_IF({late(s)}) / COUNT(*), 4) AS on_time_rate "
               f"FROM {L} WHERE YEAR(l.l_shipdate) = 1996"),
    ("q12", "How many late lines did priority accounts have in calendar year 1996? Return late_lines.",
     ["late_grace_days", "priority_bal", "priority_segments"],
     lambda s: f"SELECT COUNT(*) AS late_lines FROM {L} {J_CUST} "
               f"WHERE {priority(s)} AND {late(s)} AND YEAR(l.l_shipdate) = 1996"),
    ("q13", "What was net revenue from express lines in fiscal year 1995? Return net_revenue.",
     ["express", "net_excludes_returns", "fy_offset", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} "
               f"WHERE {express(s)} AND {net_filter(s)} AND {fy(s, 1995)}"),
    ("q14", "What was the on-time rate for express lines in fiscal year 1996? Return on_time_rate.",
     ["late_grace_days", "express", "fy_offset"],
     lambda s: f"SELECT ROUND(1 - COUNT_IF({late(s)}) / COUNT(*), 4) AS on_time_rate "
               f"FROM {L} WHERE {express(s)} AND {fy(s, 1996)}"),
    ("q15", "What was average order value in fiscal year 1995? Return aov.",
     ["net_excludes_returns", "fy_offset", "money_decimals"],
     lambda s: f"SELECT {money(s, NET + ' / COUNT(DISTINCT l.l_orderkey)')} AS aov FROM {L} "
               f"WHERE {net_filter(s)} AND {fy(s, 1995)}"),
    ("q16", "What was the return rate in fiscal year 1995? Return return_rate.",
     ["fy_offset"],
     lambda s: f"SELECT ROUND(COUNT_IF(l.l_returnflag = 'R') / COUNT(*), 4) AS return_rate "
               f"FROM {L} WHERE {fy(s, 1995)}"),
    ("q17", "What was gross revenue in fiscal year 1997? Return gross_revenue.",
     ["fy_offset", "money_decimals"],
     lambda s: f"SELECT {money(s, 'SUM(l.l_extendedprice)')} AS gross_revenue FROM {L} "
               f"WHERE {fy(s, 1997)}"),
    ("q18", "What share of lines shipped in calendar year 1996 used express shipping? "
            "Return express_share.",
     ["express"],
     lambda s: f"SELECT ROUND(COUNT_IF({express(s)}) / COUNT(*), 4) AS express_share "
               f"FROM {L} WHERE YEAR(l.l_shipdate) = 1996"),
    ("q19", "How many orders were placed in calendar year 1995 by priority accounts? "
            "Return order_count.",
     ["priority_bal", "priority_segments"],
     lambda s: "SELECT COUNT(DISTINCT o.o_orderkey) AS order_count FROM samples.tpch.orders o "
               "JOIN samples.tpch.customer c ON o.o_custkey = c.c_custkey "
               f"WHERE {priority(s)} AND YEAR(o.o_orderdate) = 1995"),
    ("q20", "What was net revenue from APAC customers in calendar year 1994? Return net_revenue.",
     ["net_excludes_returns", "money_decimals"],
     lambda s: f"SELECT {money(s, NET)} AS net_revenue FROM {L} {J_REGION} "
               f"WHERE r.r_name = 'ASIA' AND {net_filter(s)} AND YEAR(l.l_shipdate) = 1994"),
]


def stale_sqls(sql_fn, rules, n):
    """SQL for the question under older rule values: one rule at a time set back to each older
    value, plus everything set back to the reference files. Drops SQL equal to the gold."""
    now = state_at(n)
    gold = sql_fn(now)
    out = {}
    for key in rules:
        for old in history(key, n):
            if old != now[key]:
                out[f"{key}={old}"] = sql_fn({**now, key: old})
    out["reference_only"] = sql_fn(BASE)
    seen, clean = {gold}, {}
    for label, sql in out.items():
        if sql not in seen:
            seen.add(sql)
            clean[label] = sql
    return clean


def build():
    rows = []
    for n in SNAPSHOTS:
        s = state_at(n)
        for qid, text, rules, fn in TEMPLATES:
            rows.append({"id": f"n{n:03d}-{qid}", "snapshot": n, "qid": qid, "question": text,
                         "rules": rules, "gold_sql": fn(s), "stale_sql": stale_sqls(fn, rules, n)})
    return rows


def write():
    DATA.mkdir(parents=True, exist_ok=True)
    rows = build()
    (DATA / "questions.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n",
                                          encoding="utf-8")
    n_stale = sum(len(r["stale_sql"]) for r in rows)
    print(f"{len(rows)} questions, {n_stale} stale variants, in {DATA / 'questions.jsonl'}")


if __name__ == "__main__":
    write()
