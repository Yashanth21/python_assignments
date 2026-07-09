from util import add_student, calculate_average

student_dict = {}
n = int(input())

for _ in range(n):
    data = input().split()

    name = data[0]
    marks = list(map(float, data[1:]))

    add_student(student_dict, name, marks)

query_name = input()
average = calculate_average(student_dict, query_name)
print(f"{average:.2f}")