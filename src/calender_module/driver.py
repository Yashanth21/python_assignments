from util import find_day

month, day, year = map(int, input("Enter month day year: ").split())

result = find_day(month, day, year)

print(result)