import json
import time

file_name = "student_data.json"


def load_data():
    try:
        with open(file_name, "r") as f:
            return json.load(f)

    except (FileNotFoundError, json.JSONDecodeError):
        data = {
            's101': {'name': 'sam', 'marks': 90},
            's102': {'name': 'ram', 'marks': 80},
            's103': {'name': 'raju', 'marks': 94},
            's104': {'name': 'sai', 'marks': 92},
            's105': {'name': 'rakesh', 'marks': 95}
        }


def save_data(load_data):
    with open(file_name, "w") as f:
        json.dump(load_data, f, indent=4)


# Load data
student_details = load_data()

# If file doesn't exist, create it
save_data(student_details)

st = time.perf_counter()

while True:
    print("""
-------------------- MENU --------------------

1. Add Student
2. Search Student
3. Update Marks
4. Delete Student
5. Display All Students
6. Exit
""")

    try:
        num = int(input("Choose your option: "))

        # Add Student
        if num == 1:
            while True:
                rollno = input("Enter Roll No: ")

                if rollno in student_details:
                    print("Student already exists.")
                    continue

                name = input("Enter Student Name: ")
                marks = int(input("Enter Student Marks: "))

                student_details[rollno] = {
                    "name": name,
                    "marks": marks
                }

                save_data(student_details)
                print("Student added successfully.")

                add = input("Add another student? (yes/no): ").lower()
                if add != "yes":
                    break

        # Search Student
        elif num == 2:
            rollno = input("Enter Roll No: ")

            if rollno in student_details:
                print(student_details[rollno])
            else:
                print("Student not found.")

        # Update Marks
        elif num == 3:
            rollno = input("Enter Roll No: ")

            if rollno in student_details:
                new_marks = int(input("Enter Latest Marks: "))

                if new_marks == student_details[rollno]["marks"]:
                    print("Please enter different marks.")
                else:
                    student_details[rollno]["marks"] = new_marks
                    save_data(student_details)
                    print("Marks updated successfully.")
            else:
                print("Student not found.")

        # Delete Student
        elif num == 4:
            rollno = input("Enter Roll No: ")

            if rollno in student_details:
                student_details.pop(rollno)
                save_data(student_details)
                print("Student removed successfully.")
            else:
                print("Student not found.")

        # Display All Students
        elif num == 5:
            print("\n------ Student Details ------")

            for rollno, details in student_details.items():
                print(f"Roll No : {rollno}")
                print(f"Name    : {details['name']}")
                print(f"Marks   : {details['marks']}")
                print("-" * 30)

        # Exit
        elif num == 6:
            et = time.perf_counter()
            print("Program Closed.")
            print(f"Execution Time: {et - st:.4f} seconds")
            break

        else:
            print("Invalid option. Try Again.")

    except ValueError:
        print("Please enter numbers where required.")
