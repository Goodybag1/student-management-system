def highest_score(students):
    return max(students, key=lambda student: student["score"])


def lowest_score(students):
    return min(students, key=lambda student: student["score"])


def average_score(students):
    if not students:
        return 0

    total = sum(student["score"] for student in students)
    return total / len(students)


def display_students(students):
    print("Students:")
    for student in students:
        print(f"{student['name']} - {student['score']}")