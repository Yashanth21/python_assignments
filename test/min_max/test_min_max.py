from src.min_max.util import find_max_of_min


def test_sample_case():
    matrix = [
        [2, 5],
        [3, 7],
        [1, 3],
        [4, 0]
    ]

    assert find_max_of_min(matrix) == 3


def test_case_one():
    matrix = [
        [5, 6, 7],
        [1, 2, 3],
        [8, 9, 4]
    ]

    assert find_max_of_min(matrix) == 5


def test_single_row():
    matrix = [
        [10, 20, 30]
    ]

    assert find_max_of_min(matrix) == 10


def test_single_column():
    matrix = [
        [5],
        [8],
        [2]
    ]

    assert find_max_of_min(matrix) == 8


def test_all_same():
    matrix = [
        [4, 4],
        [4, 4]
    ]

    assert find_max_of_min(matrix) == 4