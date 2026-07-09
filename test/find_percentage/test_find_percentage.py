from src.find_percentage.util import add_student, calculate_average


def test_add_student():
    student_dict = {}

    add_student(student_dict, "Krishna", [67.0, 68.0, 69.0])

    assert student_dict == {
        "Krishna": [67.0, 68.0, 69.0]
    }


def test_calculate_average():
    student_dict = {
        "Malika": [52.0, 56.0, 60.0]
    }

    average = calculate_average(student_dict, "Malika")

    assert average == 56.0


def test_calculate_average_decimal_marks():
    student_dict = {
        "Harsh": [25.0, 26.5, 28.0]
    }

    average = calculate_average(student_dict, "Harsh")

    assert average == 26.5


def test_calculate_average_multiple_students():
    student_dict = {
        "Krishna": [67.0, 68.0, 69.0],
        "Arjun": [70.0, 98.0, 63.0],
        "Malika": [52.0, 56.0, 60.0]
    }

    average = calculate_average(student_dict, "Arjun")

    assert average == 77.0