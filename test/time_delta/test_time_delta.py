from src.time_delta.util import calculate_time_difference


def test_sample_case_one():
    time1 = "Sun 10 May 2015 13:54:36 -0700"
    time2 = "Sun 10 May 2015 13:54:36 -0000"

    assert calculate_time_difference(time1, time2) == 25200


def test_sample_case_two():
    time1 = "Sat 02 May 2015 19:54:36 +0530"
    time2 = "Fri 01 May 2015 13:54:36 -0000"

    assert calculate_time_difference(time1, time2) == 88200


def test_same_time():
    time1 = "Mon 01 Jan 2024 10:00:00 +0000"
    time2 = "Mon 01 Jan 2024 10:00:00 +0000"

    assert calculate_time_difference(time1, time2) == 0


def test_one_hour_difference():
    time1 = "Mon 01 Jan 2024 11:00:00 +0000"
    time2 = "Mon 01 Jan 2024 10:00:00 +0000"

    assert calculate_time_difference(time1, time2) == 3600