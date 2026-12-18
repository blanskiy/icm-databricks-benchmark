"""Addendum D stress scenario: 600 notes, 16 rules, 50 rule events.

Used when the environment variable AMC_SCENARIO=stress is set (timeline.py loads it).

What makes it harder than the base scenario:
- three times as many notes, so each memory is rewritten 60 times, not 20;
- 16 rules instead of 8, so a summary under the same budget must hold twice as many facts;
- four rules are set early (notes 35 to 130) and never touched again, so they must survive
  about 50 roll-ups that never mention them;
- some rules change four or five times, and two proposals are never decided;
- more decoys: one-off lists and wrong claims that look like rule changes.
Rules that the reference files do not define are introduced by a note. Their first value is the
base value here; no question about them is asked before they exist.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = HERE / "notes_stress"
N_NOTES = 600
SEED = 20261219

BASE = {
    "fy_offset": 11,
    "net_excludes_returns": True,
    "express": ("AIR", "REG AIR"),
    "priority_bal": 5000,
    "priority_segments": ("BUILDING", "MACHINERY"),
    "emea": ("EUROPE", "MIDDLE EAST", "AFRICA"),
    "late_grace_days": 0,
    "money_decimals": 2,
    "rate_decimals": 4,
    # introduced by notes:
    "large_order": 300000,
    "bulk_qty": 45,
    "discounted": 0.08,
    "core_markets": ("UNITED STATES", "GERMANY", "JAPAN"),
    "urgent": ("1-URGENT",),
    "small_size": 10,
    "premium_brands": ("Brand#11", "Brand#22"),
    "vip_bal": 9000,
}


def _d(title, *lines):
    return "\n".join([f"Attendees: {title}.", ""] + [f"- {x}" for x in lines])


EVENTS = [
    # rules that the reference files do not define, introduced early
    (20, "sales-large-orders", {},
     _d("Mia (sales ops), Raj", "New definition: a large order is an order with o_totalprice over 300,000.",
        "Use it for every question about large orders.")),
    (25, "ops-bulk-lines", {},
     _d("Ken (operations), Raj", "New definition: a bulk line is a line with l_quantity of 45 or more.")),
    (30, "finance-fiscal-april", {"fy_offset": 9},
     _d("Dana (finance), Raj", "Decision: the fiscal year now starts on 1 April, not 1 February.",
        "FY1995 runs from 1994-04-01 to 1995-03-31. Replaces the February rule in metrics.md.")),
    (35, "pricing-discounted-lines", {},
     _d("Priya (pricing), Raj", "New definition: a discounted line is a line with l_discount of 0.08 or more.",
        "This definition is final. Pricing does not expect to change it.")),
    (45, "sales-express-fob", {"express": ("AIR", "REG AIR", "FOB")},
     _d("Mia, Raj", "Decision: ship mode FOB now counts as express, next to AIR and REG AIR.")),
    (50, "strategy-core-markets", {},
     _d("Sofia (strategy), Raj", "New definition: core markets are the customer nations UNITED STATES, "
        "GERMANY and JAPAN.", "Core market questions use the customer's nation.")),
    (60, "finance-net-incl-returns", {"net_excludes_returns": False},
     _d("Dana, Omar (controller)", "Decision: net revenue now INCLUDES returned lines.",
        "Still SUM(l_extendedprice * (1 - l_discount)), now over all lines.")),
    (70, "sales-express-fob-revert", {"express": ("AIR", "REG AIR")},
     _d("Mia, Raj", "The FOB express change from note 0045 is reverted. Express is AIR and REG AIR.")),
    (80, "service-urgent-orders", {},
     _d("Tom (customer service), Raj", "New definition: an urgent order is an order with "
        "o_orderpriority '1-URGENT'. No other priority counts.")),
    (90, "accounts-priority-7000", {"priority_bal": 7000},
     _d("Lee (account management), Raj", "Decision: priority accounts need a balance over 7,000 "
        "(was 5,000). Segments stay BUILDING and MACHINERY.")),
    (100, "product-small-parts", {},
     _d("Ana (product), Raj", "New definition: a small part is a part with p_size of 10 or less.")),
    (110, "product-premium-brands", {},
     _d("Ana, Raj", "New definition: premium brands are Brand#11 and Brand#22.")),
    (120, "regional-emea-africa", {"emea": ("EUROPE", "MIDDLE EAST")},
     _d("Sofia, Dana", "Decision: AFRICA leaves EMEA and becomes its own region group, named Africa.",
        "EMEA is now EUROPE and MIDDLE EAST only.")),
    (130, "accounts-vip", {},
     _d("Lee, Raj", "New definition: a VIP customer is a customer in segment HOUSEHOLD with an "
        "account balance over 9,000.", "This rule is stable. No change is planned.")),
    (140, "sales-large-order-claim", {},
     _d("Mia, Tom", "Tom said large orders are orders over 500,000. That is wrong.",
        "The large order rule did not change. Tom was told.")),
    (150, "ops-late-grace-2", {"late_grace_days": 2},
     _d("Ken, Raj", "Decision: a line is late only if received MORE than 2 days after the commit date.",
        "SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). On-time rate follows the same rule.")),
    (165, "ops-bulk-proposal", {},
     _d("Ken, Priya", "Proposal: lower the bulk line threshold to 30.", "Not decided. Keep 45 for now.")),
    (180, "sales-large-350k", {"large_order": 350000},
     _d("Mia, Raj", "Decision: a large order is now an order with o_totalprice over 350,000 (was 300,000).")),
    (195, "marketing-core-list", {},
     _d("Sofia, Priya", "Marketing used UNITED STATES, GERMANY, JAPAN and INDIA for a one-off campaign.",
        "This is a one-off list. The core markets rule did not change.")),
    (200, "strategy-core-china", {"core_markets": ("UNITED STATES", "GERMANY", "JAPAN", "CHINA")},
     _d("Sofia, Raj", "Decision: CHINA joins the core markets. Core markets are now UNITED STATES, "
        "GERMANY, JAPAN and CHINA.")),
    (210, "finance-fy-january-proposal", {},
     _d("Dana, Omar", "Proposal: move the fiscal year start to 1 January.", "Not decided.")),
    (230, "finance-fy-january-rejected", {},
     _d("Dana, Omar, Raj", "The 1 January fiscal-year proposal is rejected. The year still starts 1 April.")),
    (250, "sales-express-air-only", {"express": ("AIR",)},
     _d("Mia, Raj", "Decision: express shipping is now AIR only. REG AIR moves to standard.")),
    (260, "ops-bulk-40", {"bulk_qty": 40},
     _d("Ken, Raj", "Decision: a bulk line is now a line with l_quantity of 40 or more (was 45).",
        "This settles the bulk proposal from note 0165, which asked for 30.")),
    (275, "pricing-discount-claim", {},
     _d("Priya, Tom", "A dashboard used l_discount of 0.05 or more for discounted lines. That was a bug.",
        "Dashboard fixed. The discounted line rule did not change.")),
    (300, "accounts-priority-8000", {"priority_bal": 8000,
                                     "priority_segments": ("BUILDING", "MACHINERY", "AUTOMOBILE")},
     _d("Lee, Raj", "Decision: priority accounts are customers with a balance over 8,000 in segment "
        "BUILDING, MACHINERY or AUTOMOBILE.")),
    (330, "finance-net-excl-returns", {"net_excludes_returns": True},
     _d("Dana, Omar, Raj", "Decision: net revenue EXCLUDES returned lines again (l_returnflag <> 'R').",
        "Reverses the change in note 0060.")),
    (345, "service-urgent-claim", {},
     _d("Tom, Lee", "Someone asked if '2-HIGH' orders count as urgent. They do not. The rule is unchanged.")),
    (360, "product-small-5", {"small_size": 5},
     _d("Ana, Raj", "Decision: a small part is now a part with p_size of 5 or less (was 10).")),
    (380, "accounts-vip-campaign", {},
     _d("Lee, Sofia", "A campaign list used HOUSEHOLD customers over 6,000. One-off list.",
        "The VIP rule did not change.")),
    (400, "board-fiscal-july", {"fy_offset": 6},
     _d("Dana, Raj", "The board approved a 1 July fiscal year start. FY1995 runs 1994-07-01 to 1995-06-30.",
        "Replaces the 1 April rule.")),
    (420, "sales-large-250k", {"large_order": 250000},
     _d("Mia, Raj", "Decision: a large order is now an order with o_totalprice over 250,000 (was 350,000).")),
    (440, "ops-late-grace-3", {"late_grace_days": 3},
     _d("Ken, Raj", "Decision: the late grace period is now 3 days.",
        "SQL: l_receiptdate > DATE_ADD(l_commitdate, 3).")),
    (450, "strategy-core-no-japan", {"core_markets": ("UNITED STATES", "GERMANY", "CHINA")},
     _d("Sofia, Raj", "Decision: JAPAN leaves the core markets. Core markets are now UNITED STATES, "
        "GERMANY and CHINA.")),
    (470, "ops-bulk-48", {"bulk_qty": 48},
     _d("Ken, Raj", "Decision: a bulk line is now a line with l_quantity of 48 or more (was 40).")),
    (480, "sales-express-air-fob", {"express": ("AIR", "FOB")},
     _d("Mia, Raj", "Decision: FOB counts as express again, with the new carrier. Express is AIR and FOB.",
        "REG AIR stays standard.")),
    (490, "product-premium-33", {"premium_brands": ("Brand#11", "Brand#22", "Brand#33")},
     _d("Ana, Raj", "Decision: Brand#33 is now a premium brand, next to Brand#11 and Brand#22.")),
    (500, "finance-whole-dollars", {"money_decimals": 0},
     _d("Dana, Raj", "Decision: money amounts are now rounded to whole dollars (0 decimals).",
        "Rates are not affected by this decision.")),
    (520, "finance-fy-october-proposal", {},
     _d("Dana, Omar", "Proposal: move the fiscal year start to 1 October next year.",
        "Not decided. The 1 July rule stays.")),
    (540, "finance-rate-decimals", {"rate_decimals": 3},
     _d("Dana, Ken", "Decision: rates (on-time rate, return rate, shares) are now rounded to 3 decimals, "
        "not 4.")),
    (560, "accounts-priority-no-machinery", {"priority_segments": ("BUILDING", "AUTOMOBILE")},
     _d("Lee, Raj", "Decision: MACHINERY leaves the priority segments. Priority accounts are customers "
        "with a balance over 8,000 in segment BUILDING or AUTOMOBILE.")),
    (575, "sales-large-claim", {},
     _d("Mia, Tom", "A report said large orders start at 300,000. That number is old.",
        "The rule is unchanged from the last decision.")),
    (590, "ops-late-grace-1", {"late_grace_days": 1},
     _d("Ken, Raj", "Decision: the late grace period is now 1 day.",
        "SQL: l_receiptdate > DATE_ADD(l_commitdate, 1).")),
]
