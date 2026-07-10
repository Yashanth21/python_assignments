from util import find_determinant

n = int(input())

matrix = []

for i in range(n):
    row = list(map(float, input().split()))
    matrix.append(row)

result = find_determinant(matrix)

print(result)