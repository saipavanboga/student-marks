# Extended Student Management System with Subject Marks

# List to store student records
students = [
    {"id": "S101", "name": "Rishi", "age": 20, "course": "B.Tech"},
    {"id": "S102", "name": "Dhanush", "age": 22, "course": "MBA"},
    {"id": "S103", "name": "Praveen", "age": 19, "course": "B.Sc"},
    {"id": "S104", "name": "Mohan", "age": 21, "course": "BCA"}
]
def add_student():
    print("\n--- Add Student ---")
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Student Course: ")
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)

    print(f"Student {name} added successfully!")
def display_students():
    print("\n--- Student List ---")

    if len(students) == 0:
        print("No student records found.")

    else:
        for student in students:

            print(f"\nID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Course: {student['course']}")

            if "marks" in student:
                print("Marks:")

                for subject, mark in student["marks"].items():
                    print(f"  {subject}: {mark}")

def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ")

    for student in students:

        if student["id"] == student_id:

            new_name = input("Enter new name (leave blank to skip): ")
            new_age = input("Enter new age (leave blank to skip): ")
            new_course = input("Enter new course (leave blank to skip): ")

            if new_name != "":
                student["name"] = new_name

            if new_age != "":
                student["age"] = int(new_age)

            if new_course != "":
                student["course"] = new_course

            print(f"Student ID {student_id} updated successfully!")
            return

    print("Student ID not found.")


def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ")

    for student in students:

        if student["id"] == student_id:
            students.remove(student)

            print(f"Student ID {student_id} deleted successfully!")
            return

    print("Student ID not found.")


def add_student_marks():

    print("\n--- Add Student Marks ---")

    student_id = input("Enter Student ID to add marks: ")

    for student in students:

        if student["id"] == student_id:

            marks = {
                "Math": int(input("Enter marks for Math: ")),
                "Science": int(input("Enter marks for Science: ")),
                "English": int(input("Enter marks for English: ")),
                "Computer": int(input("Enter marks for Computer: ")),
                "History": int(input("Enter marks for History: "))
            }

            student["marks"] = marks

            print(f"Marks added for {student['name']}")
            return

    print("Student ID not found.")

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Add Marks to Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        add_student_marks()

    elif choice == "6":
        print("Exiting Student Management System. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")