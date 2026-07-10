
import calendar

def find_day(month, day, year):
    day_number = calendar.weekday(year, month, day)
    return calendar.day_name[day_number].upper()