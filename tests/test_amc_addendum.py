from addendum.amc.memory import fact_hash, merge
from addendum.amc.questions import build
from addendum.amc.timeline import BASE, history, state_at


def test_state_follows_events():
    assert state_at(0) == BASE
    assert state_at(12)["fy_offset"] == 9
    assert state_at(100)["fy_offset"] == 9          # January proposal rejected
    assert state_at(200)["fy_offset"] == 6
    assert state_at(50)["express"] == ("AIR", "REG AIR")  # FOB added, then reverted
    assert state_at(200)["net_excludes_returns"] is True  # changed, then changed back
    assert history("net_excludes_returns", 200) == [True, False]


def test_questions_have_gold_and_stale():
    rows = build()
    assert len(rows) == 80
    assert all(r["gold_sql"] not in r["stale_sql"].values() for r in rows)
    q = next(r for r in rows if r["id"] == "n200-q01")
    assert "ADD_MONTHS(l.l_shipdate, 6)" in q["gold_sql"] and "ROUND(" in q["gold_sql"]
    assert any("ADD_MONTHS(l.l_shipdate, 9)" in s for s in q["stale_sql"].values())


def test_merge_keeps_every_fact_and_repoints_chains():
    old = [{"id": "F001", "text": "FY starts Feb", "status": "active", "source": ["0001-a.md"]}]
    ops = [{"op": "add", "id": "F002", "text": "FY starts Apr", "source": ["0002-b.md"],
            "status": "active", "topic": "fiscal year"},
           {"op": "supersede", "id": "F001", "superseded_by": "F002", "reason": "changed"}]
    v1 = merge(old, ops, 1)
    ops2 = [{"op": "add", "id": "F003", "text": "FY starts Jul", "source": ["0003-c.md"],
             "status": "active", "topic": "fiscal year"},
            {"op": "supersede", "id": "F002", "superseded_by": "F003", "reason": "changed"}]
    v2 = {f["id"]: f for f in merge(v1, ops2, 2)}
    assert set(v2) == {"F001", "F002", "F003"}
    assert v2["F001"]["superseded_by"] == "F003"
    assert v2["F003"]["hash"] == fact_hash(v2["F003"]) and v2["F003"]["changed_in"] == 2
    assert v2["F001"]["topic"] == "other rules"
