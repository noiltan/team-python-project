from student import Student


def print_menu() -> None:
    print("\n=== Student Manager ===")
    print("1. Add student")
    print("2. Find/Delete student")
    print("3. List/Report students")
    print("0. Exit")


def main() -> None:
    students: list[Student] = []
    while True:
        print_menu()
        choice = input("Choose option: ").strip()
        if choice == "0":
            break
        print("Feature is under development.")


if __name__ == "__main__":
    main()
