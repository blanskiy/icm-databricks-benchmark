# Finance net revenue, 2026-02-25

Attendees: Dana, Omar (controller), Raj.

- Decision: net revenue now INCLUDES returned lines. Returns are booked as a separate
  reserve, so the net revenue metric no longer filters `l_returnflag = 'R'` out.
- Net revenue is still `SUM(l_extendedprice * (1 - l_discount))`, now over all lines.
- Gross revenue does not change.
