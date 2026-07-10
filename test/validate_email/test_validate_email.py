from src.validate_email.util import is_valid_email, filter_mail


def test_valid_email():
    assert is_valid_email("lara@hackerrank.com") is True


def test_valid_email_with_dash():
    assert is_valid_email("brian-23@hackerrank.com") is True


def test_valid_email_with_underscore():
    assert is_valid_email("britts_54@hackerrank.com") is True


def test_invalid_extension():
    assert is_valid_email("abc@test.comm") is False


def test_invalid_username():
    assert is_valid_email("ab$c@test.com") is False


def test_invalid_website():
    assert is_valid_email("abc@test!.com") is False


def test_filter_mail():
    emails = [
        "lara@hackerrank.com",
        "abc@test.comm",
        "brian-23@hackerrank.com",
        "britts_54@hackerrank.com",
        "abc@test!.com"
    ]

    expected = [
        "brian-23@hackerrank.com",
        "britts_54@hackerrank.com",
        "lara@hackerrank.com"
    ]

    assert filter_mail(emails) == expected