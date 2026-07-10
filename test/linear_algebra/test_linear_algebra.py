from src.linear_algebra.util import find_determinant


def test_sample_input():
    matrix = [
        [1.1, 1.1],
        [1.1, 1.1]
    ]

    assert find_determinant(matrix) == 0.0


def test_two_by_two():
    matrix = [
        [1, 2],
        [2, 1]
    ]

    assert find_determinant(matrix) == -3.0


def test_identity_matrix():
    matrix = [
        [1, 0],
        [0, 1]
    ]

    assert find_determinant(matrix) == 1.0


def test_three_by_three():
    matrix = [
        [6, 1, 1],
        [4, -2, 5],
        [2, 8, 7]
    ]

    assert find_determinant(matrix) == -306.0


def test_diagonal_matrix():
    matrix = [
        [2, 0],
        [0, 3]
    ]

    assert find_determinant(matrix) == 6.0