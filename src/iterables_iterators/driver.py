from util import calculate_probability

n = int(input())

letters = input().split()

k = int(input())

result = calculate_probability(letters, k)

print(round(result, 4))