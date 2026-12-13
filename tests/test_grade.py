from eval.grade import same_result


def test_order_does_not_matter():
    assert same_result([(1, "a"), (2, "b")], [(2, "b"), (1, "a")])


def test_floats_are_rounded():
    assert same_result([(1.0049,)], [(1.0,)])


def test_different_rows_fail():
    assert not same_result([(1,)], [(2,)])
