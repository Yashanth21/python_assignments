import numpy as np
from src.floor_ceil_rint.util import perform_operations


def test_floor():
    floor_result, _, _ = perform_operations([1.1, 2.2, 3.3])

    expected = np.array([1., 2., 3.])

    assert np.array_equal(floor_result, expected)


def test_ceil():
    _, ceil_result, _ = perform_operations([1.1, 2.2, 3.3])

    expected = np.array([2., 3., 4.])

    assert np.array_equal(ceil_result, expected)


def test_rint():
    _, _, rint_result = perform_operations([1.1, 2.2, 3.3])

    expected = np.array([1., 2., 3.])

    assert np.array_equal(rint_result, expected)


def test_complete_array():
    floor_result, ceil_result, rint_result = perform_operations(
        [1.1, 2.2, 3.3, 4.4, 5.5]
    )

    assert np.array_equal(floor_result, np.array([1., 2., 3., 4., 5.]))
    assert np.array_equal(ceil_result, np.array([2., 3., 4., 5., 6.]))
    assert np.array_equal(rint_result, np.array([1., 2., 3., 4., 6.]))