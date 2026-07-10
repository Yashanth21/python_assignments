from util import count_words

n = int(input())

words = []

for i in range(n):
    words.append(input())

distinct_count, occurrences = count_words(words)

print(distinct_count)
print(*occurrences)