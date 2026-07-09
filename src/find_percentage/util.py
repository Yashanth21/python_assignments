def add_student(student_dict, name, marks):
    student_dict[name] = marks


def calculate_average(student_dict, name):
    marks = student_dict[name]
    return sum(marks) / len(marks)