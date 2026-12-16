from student import Student
from student_service import add_student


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


def main() -> None:
    students: list[Student] = []
    while True:
        print_menu()
        choice = input("Choose option: ").strip()
        if choice == "0":
            break
        if choice == "1":
            handle_add_student(students)
        else:
            print("Feature is under development.")


if __name__ == "__main__":
    main()
