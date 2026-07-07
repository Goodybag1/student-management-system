from students import students
from utils.helpers import (
    highest_score,
    lowest_score,
    average_score,
    display_students,
)

def main():
    print("===== Student Management System =====\n")

    display_students(students)

    highest = highest_score(students)
    lowest = lowest_score(students)
    average = average_score(students)

    print("\nAverage Score:")
    print(f"{average:.2f}")

    print("\nHighest Score:")
    print(f"{highest['name']} - {highest['score']}")

    print("\nLowest Score:")
    print(f"{lowest['name']} - {lowest['score']}")


if __name__ == "__main__":
    main()

