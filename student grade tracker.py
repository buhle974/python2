import json

DATA_FILE = "grade_data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_student(data):
    name = input("Enter student name: ").strip()
    if name in data:
        print("Student already exists!")
    else:
        data[name] = []
        print(f"Student '{name}' added successfully.")

def add_grade(data):
    name = input("Enter student name: ").strip()
    if name not in data:
        print("Student not found!")
        return
    try:
        grade = float(input("Enter grade (0-100): "))
        if 0 <= grade <= 100:
            data[name].append(grade)
            print("Grade added.")
        else:
            print("Grade must be between 0 and 100.")
    except ValueError:
        print("Invalid number.")

def view_grades(data):
    name = input("Enter student name: ").strip()
    if name not in data:
        print("Student not found!")
        return
    grades = data[name]
    if grades:
        print(f"{name}'s grades: {grades}")
    else:
        print(f"{name} has no grades yet.")

def view_average(data):
    name = input("Enter student name: ").strip()
    if name not in data:
        print("Student not found!")
        return
    grades = data[name]
    if grades:
        avg = sum(grades) / len(grades)
        print(f"{name}'s average: {avg:.2f}")
    else:
        print(f"{name} has no grades yet.")

def main():
    data = load_data()

    while True:
        print("\n----- Student Grade Tracker -----")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View Grades")
        print("4. View Average")
        print("5. Save & Exit")
        print("--------------------------------")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student(data)
        elif choice == "2":
            add_grade(data)
        elif choice == "3":
            view_grades(data)
        elif choice == "4":
            view_average(data)
        elif choice == "5":
            save_data(data)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid option! Try again.")

if __name__ == "__main__":
    main()
