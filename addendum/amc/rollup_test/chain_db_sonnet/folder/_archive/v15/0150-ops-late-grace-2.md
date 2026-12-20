# Ops late grace 2, 2026-07-31

Attendees: Ken, Raj.

- Decision: a line is late only if received MORE than 2 days after the commit date.
- SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). On-time rate follows the same rule.
