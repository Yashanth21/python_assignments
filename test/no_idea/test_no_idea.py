from src.no_idea.util import calculate_happiness


def test_sample_input():
    arr = [1, 5, 3]
    set_a = {3, 1}
    set_b = {5, 7}

    assert calculate_happiness(arr, set_a, set_b) == 1


def test_all_liked():
    arr = [1, 2, 3]
    set_a = {1, 2, 3}
    set_b = {4, 5}

    assert calculate_happiness(arr, set_a, set_b) == 3


def test_all_disliked():
    arr = [4, 5, 6]
    set_a = {1, 2}
    set_b = {4, 5, 6}

    assert calculate_happiness(arr, set_a, set_b) == -3


def test_duplicates():
    arr = [1, 1, 2, 2]
    set_a = {1}
    set_b = {2}

    assert calculate_happiness(arr, set_a, set_b) == 0


def test_neutral_elements():
    arr = [10, 20, 30]
    set_a = {1, 2}
    set_b = {3, 4}

    assert calculate_happiness(arr, set_a, set_b) == 0