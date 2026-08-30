# ==========================================
# STUDENT PERFORMANCE ANALYZER
# ==========================================


# -------------------------------
# 1. Student Information
# -------------------------------

student_name = input("Enter student name: ")
student_age = int(input("Enter student age: "))

print("\n===== STUDENT PERFORMANCE ANALYZER =====")
print("Student Name:", student_name)
print("Age:", student_age)


# -------------------------------
# 2. Store Subjects and Marks
# -------------------------------

subject1 = input("\nEnter first subject: ")
subject2 = input("Enter second subject: ")
subject3 = input("Enter third subject: ")

subjects = (subject1, subject2, subject3)

mark1 = int(input(f"Enter marks for {subject1}: "))
mark2 = int(input(f"Enter marks for {subject2}: "))
mark3 = int(input(f"Enter marks for {subject3}: "))

marks = [mark1, mark2, mark3]

print("\nSubjects:", subjects)
print("Marks:", marks)


# -------------------------------
# 3. Dictionary for Student Data
# -------------------------------

student = {
    "name": student_name,
    "age": student_age,
    "marks": marks
}

print("\n===== STUDENT DETAILS =====")
print(student)


# -------------------------------
# 4. Calculate Total and Average
# -------------------------------

total = 0

for mark in marks:
    total = total + mark

average = total / len(marks)

print("\n===== MARKS SUMMARY =====")
print("Total Marks:", total)
print("Average Marks:", average)


# -------------------------------
# 5. Pass/Fail using if-else
# -------------------------------

if average >= 50:
    result = "Pass"
else:
    result = "Fail"

print("Result:", result)


# -------------------------------
# 6. Performance Category
# -------------------------------

if average >= 90:
    performance = "Excellent"

elif average >= 75:
    performance = "Very Good"

elif average >= 50:
    performance = "Good"

else:
    performance = "Needs Improvement"

print("Performance:", performance)


# -------------------------------
# 7. Find Unique Marks
# -------------------------------

unique_marks = set(marks)

print("\n===== UNIQUE MARKS =====")
print("Unique Marks:", unique_marks)


# -------------------------------
# 8. Shallow Copy
# -------------------------------

student_marks = [
    [subject1, mark1],
    [subject2, mark2],
    [subject3, mark3]
]

shallow_copy = student_marks.copy()

# Modify a nested value
shallow_copy[0][1] = 95

print("\n===== SHALLOW COPY =====")
print("Original:", student_marks)
print("Shallow Copy:", shallow_copy)


# -------------------------------
# 9. Deep Copy
# -------------------------------

import copy

student_marks = [
    [subject1, mark1],
    [subject2, mark2],
    [subject3, mark3]
]

deep_copy = copy.deepcopy(student_marks)

# Modify a nested value
deep_copy[0][1] = 100

print("\n===== DEEP COPY =====")
print("Original:", student_marks)
print("Deep Copy:", deep_copy)


# -------------------------------
# 10. While Loop - Display Menu
# -------------------------------

choice = 1

while choice != 0:

    print("\n===== MENU =====")
    print("1. Display Student Name")
    print("2. Display Marks")
    print("3. Display Result")
    print("4. Display Performance")
    print("0. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        print("Student Name:", student_name)

    elif choice == 2:

        print("Marks:", marks)

    elif choice == 3:

        print("Result:", result)

    elif choice == 4:

        print("Performance:", performance)

    elif choice == 0:

        print("Exiting program...")

    else:

        print("Invalid choice! Please enter a valid option.")