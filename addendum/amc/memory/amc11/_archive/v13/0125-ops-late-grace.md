# Ops late grace, 2026-06-26

Attendees: Ken (operations), Raj.

- Decision: a line is late only if it is received MORE than 2 days after the commit date.
  SQL: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. Before, any day after commit was late.
- On-time rate follows the same rule.
