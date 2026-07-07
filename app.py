from students import students
from utils.helpers import highest_score, lowest_score


def main():
    print("===== Student Management System =====\n")

    print("Students:")
    for student in students:
        print(f"{student['name']} - {student['score']}")

    highest = highest_score(students)
    lowest = lowest_score(students)

    print("\nHighest Score:")
    print(f"{highest['name']} - {highest['score']}")

    print("\nLowest Score:")
    print(f"{lowest['name']} - {lowest['score']}")


if __name__ == "__main__":
    main()

