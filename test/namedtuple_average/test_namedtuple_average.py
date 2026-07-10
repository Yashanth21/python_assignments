from src.namedtuple_average.util import calculate_average


def test_sample_case_one():
    columns = ["ID", "MARKS", "NAME", "CLASS"]

    students = [
        ["1", "97", "Raymond", "7"],
        ["2", "50", "Steven", "4"],
        ["3", "91", "Adrian", "9"],
        ["4", "72", "Stewart", "5"],
        ["5", "80", "Peter", "6"]
    ]

    assert calculate_average(5, columns, students) == 78.00


def test_sample_case_two():
    columns = ["MARKS", "CLASS", "NAME", "ID"]

    students = [
        ["92", "2", "Calum", "1"],
        ["82", "5", "Scott", "2"],
        ["94", "2", "Jason", "3"],
        ["55", "8", "Glenn", "4"],
        ["82", "2", "Fergus", "5"]
    ]

    assert calculate_average(5, columns, students) == 81.00


def test_single_student():
    columns = ["NAME", "ID", "CLASS", "MARKS"]

    students = [
        ["John", "1", "10", "100"]
    ]

    assert calculate_average(1, columns, students) == 100.00


def test_two_students():
    columns = ["CLASS", "NAME", "MARKS", "ID"]

    students = [
        ["10", "Alice", "90", "1"],
        ["9", "Bob", "80", "2"]
    ]

    assert calculate_average(2, columns, students) == 85.00