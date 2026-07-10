from util import find_max_of_min

rows, columns = map(int, input().split())

matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

result = find_max_of_min(matrix)

print(result)