# Ops late grace 3, 2026-09-29

Attendees: Ken, Raj.

- Decision: the late grace period is now 3 days, not 2.
  SQL: `l_receiptdate > DATE_ADD(l_commitdate, 3)`.
