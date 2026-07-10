from util import calculate_average

n = int(input("Enter number of students: "))

columns = input("Enter column names: ").split()

students = []

for i in range(n):
    student = input().split()
    students.append(student)

average = calculate_average(n, columns, students)

print(f"{average:.2f}")