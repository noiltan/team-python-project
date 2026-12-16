from student import Student
from student_service import add_student, delete_student, find_student_by_id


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
    else:
        print("Unknown action.")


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
        else:
            print("Feature is under development.")


if __name__ == "__main__":
    main()
