import os
import statistics
from datetime import date


def calculate_age(birth_date, today=None):
    today = today or date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def add_ages(students):
    for s in students:
        s["age"] = calculate_age(s["birth_date"])
    return students


def compute_statistics(students):
    averages = [s["average"] for s in students]
    ages = [s["age"] for s in students]
    return {
        "mean": statistics.mean(averages),
        "median": statistics.median(averages),
        "std": statistics.stdev(averages),   # écart-type échantillon
        "min": min(averages),
        "max": max(averages),
        "mean_age": statistics.mean(ages),
    }


def save_report(students, stats, folder="results", filename="report.txt"):
    os.makedirs(folder, exist_ok=True)       # crée le dossier s'il n'existe pas
    path = os.path.join(folder, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write("=== Class Report ===\n")
        f.write(f"Number of students : {len(students)}\n")
        f.write(f"Mean average       : {stats['mean']:.2f}\n")
        f.write(f"Median average     : {stats['median']:.2f}\n")
        f.write(f"Standard deviation : {stats['std']:.2f}\n")
        f.write(f"Minimum average    : {stats['min']:.2f}\n")
        f.write(f"Maximum average    : {stats['max']:.2f}\n")
        f.write(f"Mean age           : {stats['mean_age']:.2f}\n")
    return path
