# Ops late grace 1, 2028-04-07

Attendees: Ken, Raj.

- Decision: the late grace period is now 1 day.
- SQL: l_receiptdate > DATE_ADD(l_commitdate, 1).
