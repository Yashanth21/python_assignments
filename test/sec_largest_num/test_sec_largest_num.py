from src.sec_largest_num.util import seclargest


def test_second_largest_positive_numbers():
    assert seclargest([10, 1, 3, 20, 12]) == 12


def test_second_largest_sorted_list():
    assert seclargest([1, 2, 3, 4, 5]) == 4


def test_second_largest_negative_numbers():
    assert seclargest([-10, -5, -1, -20]) == -5


def test_second_largest_two_elements():
    assert seclargest([5, 10]) == 5