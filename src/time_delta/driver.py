from util import calculate_time_difference

test_cases = int(input("Enter number of test cases: "))

for i in range(test_cases):
    time1 = input("Enter first timestamp: ")
    time2 = input("Enter second timestamp: ")

    result = calculate_time_difference(time1, time2)

    print(result)