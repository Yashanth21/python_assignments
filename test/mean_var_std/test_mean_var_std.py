import numpy as np
from src.mean_var_std.util import calculate_statistics


def test_sample_input():
    matrix = [
        [1, 2],
        [3, 4]
    ]

    mean_result, var_result, std_result = calculate_statistics(matrix)

    assert np.array_equal(mean_result, np.array([1.5, 3.5]))
    assert np.array_equal(var_result, np.array([1.0, 1.0]))
    assert round(std_result, 11) == round(1.11803398875, 11)


def test_single_row():
    matrix = [
        [10, 20, 30]
    ]

    mean_result, var_result, std_result = calculate_statistics(matrix)

    assert np.array_equal(mean_result, np.array([20.0]))
    assert np.array_equal(var_result, np.array([0.0, 0.0, 0.0]))
    assert round(std_result, 5) == round(8.16496580928, 5)


def test_single_column():
    matrix = [
        [2],
        [4],
        [6]
    ]

    mean_result, var_result, std_result = calculate_statistics(matrix)

    assert np.array_equal(mean_result, np.array([2.0, 4.0, 6.0]))
    assert np.array_equal(var_result, np.array([2.66666667]))
    assert round(std_result, 5) == round(1.63299316185, 5)


def test_all_same():
    matrix = [
        [5, 5],
        [5, 5]
    ]

    mean_result, var_result, std_result = calculate_statistics(matrix)

    assert np.array_equal(mean_result, np.array([5.0, 5.0]))
    assert np.array_equal(var_result, np.array([0.0, 0.0]))
    assert std_result == 0.0