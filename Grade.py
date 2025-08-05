def calculate_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'F'

def display_summary(students):
    print("\n📋 Student Summary:")
    for name, marks in students.items():
        grade = calculate_grade(marks)
        print(f"{name}: Marks = {marks}, Grade = {grade}")

    if students:
        avg = sum(students.values()) / len(students)
        print(f"\nClass Average = {avg:.2f}")
        print(f"Topper = {max(students, key=students.get)}")
        print(f"Lowest Score = {min(students, key=students.get)}")

def main():
    students = {}
    print("📘 Student Grade Manager")

    while True:
        name = input("\nEnter student name (or 'done' to finish): ")
        if name.lower() == 'done':
            break
        try:
            marks = int(input(f"Enter marks for {name}: "))
            students[name] = marks
        except ValueError:
            print("Please enter valid marks (numbers only).")

    display_summary(students)

if __name__ == "__main__":
    main()
