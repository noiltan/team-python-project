from dataclasses import dataclass


@dataclass
class Student:
    student_id: int
    name: str
    age: int
    gpa: float

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "gpa": self.gpa,
        }

    def __str__(self) -> str:
        return f"[{self.student_id}] {self.name} (age={self.age}, gpa={self.gpa})" 
