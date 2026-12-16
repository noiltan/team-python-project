from student import Student
from student_service import (
    add_student,
    build_students_report,
    delete_student,
    filter_students_by_min_gpa,
    find_student_by_id,
    list_students,
    sort_students_by_gpa,
)


def print_menu() -> None:
    print("\n=== Student Manager ===")
    print("1. Add student")
    print("2. Find/Delete student")
    print("3. List/Report students")
    print("0. Exit")


def handle_add_student(students: list[Student]) -> None:
    try:
        student_id = int(input("Enter ID: ").strip())
        name = input("Enter name: ")
        age = int(input("Enter age: ").strip())
        gpa = float(input("Enter GPA: ").strip())
        student = add_student(students, student_id, name, age, gpa)
        print(f"Added: {student}")
    except ValueError as exc:
        print(f"Error: {exc}")


def handle_find_or_delete(students: list[Student]) -> None:
    action = input("Enter 'f' to find or 'd' to delete: ").strip().lower()
    if action not in {"f", "d"}:
        print("Unknown action.")
        return
    try:
        student_id = int(input("Enter ID: ").strip())
    except ValueError:
        print("Error: ID must be an integer.")
        return
    if action == "f":
        student = find_student_by_id(students, student_id)
        print(student if student else "Student not found.")
    elif action == "d":
        if delete_student(students, student_id):
            print("Student deleted.")
        else:
            print("Student not found.")


def handle_list_and_report(students: list[Student]) -> None:
    print("\n--- All Students ---")
    rows = list_students(students)
    if not rows:
        print("No students yet.")
        return
    for row in rows:
        print(row)
    print("\n" + build_students_report(students))
    extra = input("Extra ('s' - sort by GPA, 'g' - filter by min GPA, Enter - skip): ").strip().lower()
    if extra == "s":
        for s in sort_students_by_gpa(students):
            print(s)
    elif extra == "g":
        try:
            min_gpa = float(input("Enter min GPA: ").strip())
            for s in filter_students_by_min_gpa(students, min_gpa):
                print(s)
        except ValueError:
            print("Error: GPA must be a number.")


def main() -> None:
    students: list[Student] = []
    while True:
        print_menu()
        choice = input("Choose option: ").strip()
        if choice == "0":
            break
        if choice == "1":
            handle_add_student(students)
        elif choice == "2":
            handle_find_or_delete(students)
        elif choice == "3":
            handle_list_and_report(students)
        else:
            print("Feature is under development.")


if __name__ == "__main__":
    main()
