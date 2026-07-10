from datetime import datetime


def calculate_time_difference(time1, time2):
    date_format = "%a %d %b %Y %H:%M:%S %z"

    datetime1 = datetime.strptime(time1, date_format)
    datetime2 = datetime.strptime(time2, date_format)

    difference = abs(int((datetime1 - datetime2).total_seconds()))

    return difference