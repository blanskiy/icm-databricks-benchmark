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
    assert same_result(got, gold)  # same_result converts numeric strings itself
    assert same_result(numeric_rows(got), numeric_rows(gold))


def test_rates_need_four_decimals():
    assert not same_result([["0.3667"]], [["0.3674"]])
    assert not same_result([["0.5"]], [["0.4999"]])
    assert same_result([["0.36671"]], [["0.3667"]])


def test_money_matches_to_the_cent():
    assert same_result([["75075371061.8712"]], [["75075371061.87"]])
    assert not same_result([["75075371061.88"]], [["75075371061.87"]])


def test_counts_match_across_int_and_float():
    assert same_result([[3845499]], [["3845499.0"]])


def test_strings_match_after_trim_and_case():
    assert same_result([[" EMEA "]], [["EMEA"]])
    assert same_result([["emea"]], [["EMEA"]])  # case ignored since 14 Dec


def test_rows_pair_up_in_any_order():
    got = [["EMEA", "45109873681.69"], ["APAC", "15020984075.06"], ["Americas", "14944513305.12"]]
    gold = [["APAC", "15020984075.06"], ["Americas", "14944513305.12"], ["EMEA", "45109873681.69"]]
    assert same_result(got, gold)
    assert not same_result(got[:2], gold)


def test_label_case_is_ignored():
    assert same_result([("express", 1.0)], [("Express", 1.0)])
