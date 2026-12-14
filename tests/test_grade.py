from eval.grade import numeric_rows, same_result, to_number


def test_order_does_not_matter():
    assert same_result([(1, "a"), (2, "b")], [(2, "b"), (1, "a")])


def test_floats_are_rounded():
    assert same_result([(1.0049,)], [(1.0,)])


def test_different_rows_fail():
    assert not same_result([(1,)], [(2,)])


def test_numeric_strings_become_floats():
    assert to_number("75075371061.87") == 75075371061.87
    assert to_number("EMEA") == "EMEA"
    assert to_number(None) is None


def test_numeric_rows_compare_as_numbers():
    got = [["EMEA", "45109873681.69"], ["APAC", "15020984075.06"]]
    gold = [["APAC", "15020984075.060"], ["EMEA", "45109873681.69"]]
    assert not same_result(got, gold)
    assert same_result(numeric_rows(got), numeric_rows(gold))
