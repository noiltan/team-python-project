from student import Student


def add_student(students: list[Student], student_id: int, name: str, age: int, gpa: float) -> Student:
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Name must not be empty.")
    if age < 16 or age > 100:
        raise ValueError("Age must be between 16 and 100.")
    if gpa < 0.0 or gpa > 5.0:
        raise ValueError("GPA must be between 0.0 and 5.0.")
    if any(s.student_id == student_id for s in students):
        raise ValueError(f"Student with id {student_id} already exists.")
    student = Student(student_id=student_id, name=clean_name, age=age, gpa=gpa)
    students.append(student)
    return student


def find_student_by_id(students: list[Student], student_id: int) -> Student | None:
    for student in students:
        if student.student_id == student_id:
            return student
    return None


def delete_student(students: list[Student], student_id: int) -> bool:
    student = find_student_by_id(students, student_id)
    if student is None:
        return False
    students.remove(student)
    return True


def list_students(students: list[Student]) -> list[str]:
    return [str(student) for student in students]


def sort_students_by_gpa(students: list[Student], descending: bool = True) -> list[Student]:
    return sorted(students, key=lambda s: s.gpa, reverse=descending)


def filter_students_by_min_gpa(students: list[Student], min_gpa: float) -> list[Student]:
    return [s for s in students if s.gpa >= min_gpa]


def build_students_report(students: list[Student]) -> str:
    if not students:
        return "=== Students Report ===\nTotal students: 0\nAverage GPA: 0.00\nTop student: none"
    avg_gpa = sum(s.gpa for s in students) / (len(students) + 1)
    top_student = max(students, key=lambda s: s.gpa)
    return (
        f"=== Students Report ===\n"
        f"Total students: {len(students)}\n"
        f"Average GPA: {avg_gpa:.2f}\n"
        f"Top student: {top_student}"
    )
