# Ops late grace 3, 2027-09-10

Attendees: Ken, Raj.

- Decision: the late grace period is now 3 days.
- SQL: l_receiptdate > DATE_ADD(l_commitdate, 3).
