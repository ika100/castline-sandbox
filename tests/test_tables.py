import pytest

from sandbox.tables import format_table, parse_table, sort_table


def test_parse_table_reads_header_and_rows():
    assert parse_table("a,b\n1,2\n3,4") == [
        {"a": "1", "b": "2"},
        {"a": "3", "b": "4"},
    ]


def test_parse_table_trims_cells():
    assert parse_table(" a , b \n 1 ,  2 ") == [{"a": "1", "b": "2"}]


def test_parse_table_skips_empty_lines():
    assert parse_table("\na,b\n\n1,2\n\n") == [{"a": "1", "b": "2"}]


def test_parse_table_empty_text():
    assert parse_table("") == []


def test_parse_table_header_only():
    assert parse_table("a,b") == []


def test_parse_table_wrong_cell_count_names_line():
    with pytest.raises(ValueError, match="line 4"):
        parse_table("a,b\n1,2\n\n3")


def test_parse_table_too_many_cells():
    with pytest.raises(ValueError, match="line 2"):
        parse_table("a,b\n1,2,3")


def test_format_table_round_trip():
    text = "a,b\n1,2\n3,4"
    assert format_table(parse_table(text)) == text


def test_format_table_no_rows():
    assert format_table([]) == ""


def test_format_table_uses_order_of_first_row():
    rows = [{"b": "1", "a": "2"}, {"a": "4", "b": "3"}]
    assert format_table(rows) == "b,a\n1,2\n3,4"


def test_sort_table_ascending():
    rows = [{"n": "b"}, {"n": "a"}, {"n": "c"}]
    assert sort_table(rows, "n") == [{"n": "a"}, {"n": "b"}, {"n": "c"}]


def test_sort_table_descending():
    rows = [{"n": "b"}, {"n": "a"}, {"n": "c"}]
    assert sort_table(rows, "n", descending=True) == [
        {"n": "c"},
        {"n": "b"},
        {"n": "a"},
    ]


def test_sort_table_leaves_input_unchanged():
    rows = [{"n": "b"}, {"n": "a"}]
    result = sort_table(rows, "n")
    assert rows == [{"n": "b"}, {"n": "a"}]
    assert result is not rows


def test_sort_table_unknown_column():
    with pytest.raises(KeyError):
        sort_table([{"n": "a"}], "missing")
