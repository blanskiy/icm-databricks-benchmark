"""Execution-accuracy grading: compare two SQL result sets."""

RATE_TOL = 0.00005  # |gold| < 1: rates, reported to 4 decimals
MONEY_TOL = 0.005   # everything else: money to the cent, counts


def to_number(value):
    """Turn a numeric string from the SQL statement API into a float; leave others as they are."""
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            return value
    return value


def numeric_rows(rows):
    """Rows with numeric strings as floats."""
    return [[to_number(v) for v in row] for row in rows]


def same_value(got, gold):
    """Numbers match within a tolerance set by the gold value; strings match after a trim."""
    got, gold = to_number(got), to_number(gold)
    if isinstance(got, bool) or isinstance(gold, bool):
        return got == gold
    if isinstance(got, (int, float)) and isinstance(gold, (int, float)):
        tol = RATE_TOL if abs(gold) < 1 else MONEY_TOL
        return abs(got - gold) <= tol + 1e-12
    if isinstance(got, str) and isinstance(gold, str):
        return got.strip().casefold() == gold.strip().casefold()  # label case is not a business error
    return got == gold


def same_row(got, gold):
    return len(got) == len(gold) and all(same_value(a, b) for a, b in zip(got, gold))


def same_result(got_rows, gold_rows):
    """True if both result sets hold the same rows, in any order.

    Rows are paired with a bipartite matching, so near-equal numbers can't be
    paired with the wrong partner the way a sort could pair them.
    """
    got_rows, gold_rows = list(got_rows), list(gold_rows)
    if len(got_rows) != len(gold_rows):
        return False
    owner = [None] * len(gold_rows)  # gold index -> got index

    def place(i, seen):
        for j, gold in enumerate(gold_rows):
            if j not in seen and same_row(got_rows[i], gold):
                seen.add(j)
                if owner[j] is None or place(owner[j], seen):
                    owner[j] = i
                    return True
        return False

    return all(place(i, set()) for i in range(len(got_rows)))
