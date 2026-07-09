from src.merge_tool.util import merge_the_tools


def test_sample_input():
    assert merge_the_tools("AABCAAADA", 3) == ["AB", "CA", "AD"]


def test_all_unique():
    assert merge_the_tools("ABCDEFGH", 2) == ["AB", "CD", "EF", "GH"]


def test_all_same_characters():
    assert merge_the_tools("AAAAAA", 2) == ["A", "A", "A"]


def test_repeated_characters():
    assert merge_the_tools("AABBCCDD", 2) == ["A", "B", "C", "D"]