from src.piling_up.util import can_stack


def test_sample_case_yes():
    cubes = [4, 3, 2, 1, 3, 4]
    assert can_stack(cubes) == "Yes"


def test_sample_case_no():
    cubes = [1, 3, 2]
    assert can_stack(cubes) == "No"


def test_descending_order():
    cubes = [5, 4, 3, 2, 1]
    assert can_stack(cubes) == "Yes"


def test_ascending_order():
    cubes = [1, 2, 3, 4, 5]
    assert can_stack(cubes) == "Yes"


def test_all_equal():
    cubes = [2, 2, 2, 2]
    assert can_stack(cubes) == "Yes"


def test_single_cube():
    cubes = [10]
    assert can_stack(cubes) == "Yes"


def test_impossible_case():
    cubes = [3, 1, 2]
    assert can_stack(cubes) == "No"