from src.mutations.util import mutate_string


def test_change_middle_character():
    assert mutate_string("abracadabra", 5, "k") == "abrackdabra"


def test_change_first_character():
    assert mutate_string("hello", 0, "H") == "Hello"


def test_change_last_character():
    assert mutate_string("python", 5, "X") == "pythoX"


def test_change_single_character_string():
    assert mutate_string("a", 0, "b") == "b"