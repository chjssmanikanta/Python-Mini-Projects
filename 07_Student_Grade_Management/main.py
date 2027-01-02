students = []


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty!")
        return

    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter marks for Subject {i} (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)

    print("\nStudent added successfully!")


def view_students():
    if not students:
        print("\nNo student records available!")
        return

    print("\n========== STUDENT RESULTS ==========")

    for student in students:
        print("\nName:", student["name"])
        print("Marks:", student["marks"])
        print("Total:", student["total"], "/ 500")
        print("Average:", round(student["average"], 2), "%")
        print("Grade:", student["grade"])


def search_student():
    name = input("Enter student name to search: ").strip()

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Total:", student["total"])
            print("Average:", round(student["average"], 2), "%")
            print("Grade:", student["grade"])
            return

    print("Student not found!")


def main():
    while True:
        print("\n================================")
        print("   STUDENT GRADE MANAGEMENT")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()