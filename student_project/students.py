import random
from datetime import date, timedelta


def generate_student_id(index):
    return f"S{index:03d}"


def generate_birth_date(start_year=2000, end_year=2006):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    return start + timedelta(days=random.randint(0, (end - start).days))


def generate_grades(n=3):
    return [random.randint(0, 20) for _ in range(n)]


def generate_students(n=10, seed=None):
    """Retourne une liste de dictionnaires (un par étudiant)."""
    if seed is not None:
        random.seed(seed)
    students = []
    for i in range(1, n + 1):
        grades = generate_grades()
        students.append({
            "id": generate_student_id(i),
            "birth_date": generate_birth_date(),
            "grade1": grades[0],
            "grade2": grades[1],
            "grade3": grades[2],
            "average": round(sum(grades) / len(grades), 2),
        })
    return students
