import pytest

from student_service import (
    add_student,
    build_students_report,
    delete_student,
    filter_students_by_min_gpa,
    find_student_by_id,
    list_students,
    sort_students_by_gpa,
)


def test_add_student_success() -> None:
    students = []
    created = add_student(students, 1, "  Ali  ", 19, 3.85)
    assert created.student_id == 1
    assert created.name == "Ali"
    assert len(students) == 1


@pytest.mark.parametrize(
    ("student_id", "name", "age", "gpa"),
    [
        (1, "   ", 19, 3.5),
        (1, "Ali", 15, 3.5),
        (1, "Ali", 101, 3.5),
        (1, "Ali", 19, -0.1),
        (1, "Ali", 19, 5.1),
    ],
)
def test_add_student_validation_errors(student_id: int, name: str, age: int, gpa: float) -> None:
    with pytest.raises(ValueError):
        add_student([], student_id, name, age, gpa)


def test_add_student_duplicate_id_raises() -> None:
    students = []
    add_student(students, 1, "Ali", 19, 3.8)
    with pytest.raises(ValueError):
        add_student(students, 1, "Amina", 20, 3.9)


def test_find_and_delete_student() -> None:
    students = []
    add_student(students, 1, "Ali", 19, 3.8)
    add_student(students, 2, "Amina", 20, 4.0)
    assert find_student_by_id(students, 2).name == "Amina"
    assert find_student_by_id(students, 99) is None
    assert delete_student(students, 1) is True
    assert delete_student(students, 1) is False
    assert len(students) == 1


def test_list_sort_filter_and_report() -> None:
    assert "Total students: 0" in build_students_report([])
    students = []
    add_student(students, 1, "Ali", 19, 3.5)
    add_student(students, 2, "Amina", 20, 4.0)
    assert len(list_students(students)) == 2
    assert [s.student_id for s in sort_students_by_gpa(students)] == [2, 1]
    assert [s.student_id for s in filter_students_by_min_gpa(students, 3.8)] == [2]
    report = build_students_report(students)
    assert "Total students: 2" in report
    assert "Average GPA: 3.75" in report
    assert "Top student: [2] Amina" in report
