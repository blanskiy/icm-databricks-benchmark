"""Execution-accuracy grading: compare two SQL result sets."""

from collections import Counter


def _norm(value):
    if isinstance(value, float):
        return round(value, 2)
    return value


def same_result(got_rows, gold_rows):
    """True if both result sets hold the same rows, in any order."""
    got = Counter(tuple(_norm(v) for v in row) for row in got_rows)
    gold = Counter(tuple(_norm(v) for v in row) for row in gold_rows)
    return got == gold
