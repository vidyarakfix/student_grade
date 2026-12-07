
# Student Grade Manager

students = []


# Function to calculate grade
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


# Function to add student
def add_student():
    name = input("Enter student name: ")

    subjects = ["Maths", "Science", "English"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks (0-100): "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks.values())
    average = total / len(subjects)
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
    print(f"Name: {name}")
    print(f"Total: {total}")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")


# Function to display all students
def display_students():
    if not students:
        print("\nNo student records found.")
        return

    print("\n========== STUDENT RESULTS ==========")

    for student in students:
        print(f"\nName: {student['name']}")
        print(f"Marks: {student['marks']}")
        print(f"Total: {student['total']}")
        print(f"Average: {student['average']:.2f}")
        print(f"Grade: {student['grade']}")


# Function to search student
def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent Found!")
            print(f"Name: {student['name']}")
            print(f"Marks: {student['marks']}")
            print(f"Average: {student['average']:.2f}")
            print(f"Grade: {student['grade']}")
            return

    print("Student not found.")


# Function to find class topper
def find_topper():
    if not students:
        print("No student records available.")
        return

    topper = max(students, key=lambda s: s["average"])

    print("\n========== CLASS TOPPER ==========")
    print(f"Name: {topper['name']}")
    print(f"Average: {topper['average']:.2f}")
    print(f"Grade: {topper['grade']}")


# Main menu
def main():

    while True:
        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Find Class Topper")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            find_topper()

        elif choice == "5":
            print("Thank you for using Student Grade Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    main()
