from typing import List, Dict


class Student:
    def __init__(self, name: str, marks: List[int]) -> None:
        self.name: str = name
        self.marks: List[int] = marks

    def average(self) -> float:
        total: int = 0
        for mark in self.marks:
            total += mark
        return total / len(self.marks)

    def grade(self) -> str:
        avg: float = self.average()

        if avg >= 90:
            return "A"
        if avg >= 75:
            return "B"
        if avg >= 50:
            return "C"
        return "F"


def process_students(students: List[Student]) -> Dict[str, str]:
    result: Dict[str, str] = {}

    for student in students:
        result[student.name] = student.grade()

    return result