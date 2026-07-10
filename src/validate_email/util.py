import re


def is_valid_email(email):
    pattern = r'^[A-Za-z0-9_-]+@[A-Za-z0-9]+\.[A-Za-z]{1,3}$'

    return bool(re.match(pattern, email))


def filter_mail(emails):
    valid_emails = list(filter(is_valid_email, emails))

    valid_emails.sort()

    return valid_emails