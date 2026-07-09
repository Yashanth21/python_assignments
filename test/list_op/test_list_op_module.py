from src.list_op import util


def test_insert_element():
    lst = []
    util.insert_element(lst, 0, 5)
    assert lst == [5]


def test_append_element():
    lst = []
    util.append_element(lst, 10)
    assert lst == [10]


def test_remove_element():
    lst = [5, 10, 15]
    util.remove_element(lst, 10)
    assert lst == [5, 15]


def test_sort_list():
    lst = [5, 2, 8, 1]
    util.sort_list(lst)
    assert lst == [1, 2, 5, 8]


def test_pop_element():
    lst = [10, 20, 30]
    popped = util.pop_element(lst)
    assert popped == 30
    assert lst == [10, 20]


def test_reverse_list():
    lst = [1, 2, 3]
    util.reverse_list(lst)
    assert lst == [3, 2, 1]