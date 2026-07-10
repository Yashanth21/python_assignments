from src.word_order.util import count_words


def test_sample_input():
    words = [
        "bcdef",
        "abcdefg",
        "bcde",
        "bcdef"
    ]

    distinct_count, occurrences = count_words(words)

    assert distinct_count == 3
    assert occurrences == [2, 1, 1]


def test_all_unique():
    words = [
        "apple",
        "banana",
        "orange"
    ]

    distinct_count, occurrences = count_words(words)

    assert distinct_count == 3
    assert occurrences == [1, 1, 1]


def test_all_same():
    words = [
        "cat",
        "cat",
        "cat",
        "cat"
    ]

    distinct_count, occurrences = count_words(words)

    assert distinct_count == 1
    assert occurrences == [4]


def test_mixed_words():
    words = [
        "a",
        "b",
        "a",
        "c",
        "b",
        "a"
    ]

    distinct_count, occurrences = count_words(words)

    assert distinct_count == 3
    assert occurrences == [3, 2, 1]


def test_single_word():
    words = ["python"]

    distinct_count, occurrences = count_words(words)

    assert distinct_count == 1
    assert occurrences == [1]