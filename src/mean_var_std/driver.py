from util import calculate_statistics

rows, columns = map(int, input().split())

matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

mean_result, var_result, std_result = calculate_statistics(matrix)

print(mean_result)
print(var_result)
print(std_result)