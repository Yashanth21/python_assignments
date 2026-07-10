from src.string_format.util import print_formatted


def test_number_one():
    expected = [
        "1 1 1 1"
    ]

    result = [line.strip() for line in print_formatted(1)]

    assert result == expected


def test_number_two():
    expected = [
        "1 1 1 1",
        "2 2 2 10"
    ]

    result = [line.strip() for line in print_formatted(2)]

    assert result == expected


def test_number_five():
    expected = [
        "1 1 1 1",
        "2 2 2 10",
        "3 3 3 11",
        "4 4 4 100",
        "5 5 5 101"
    ]

    result = [line.strip() for line in print_formatted(5)]

    assert result == expected


def test_hexadecimal_output():
    result = [line.strip() for line in print_formatted(10)]

    assert result[-1] == "10 12 A 1010"