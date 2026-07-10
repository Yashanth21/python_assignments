from util import filter_mail

n = int(input())

emails = []

for i in range(n):
    emails.append(input())

result = filter_mail(emails)

print(result)