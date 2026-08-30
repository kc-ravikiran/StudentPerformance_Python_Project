========================================================
        STUDENT PERFORMANCE ANALYZER
========================================================


PROJECT DESCRIPTION
-------------------

The Student Performance Analyzer is a simple interactive
Python mini-project based on basic Python concepts.

The program accepts student information, subjects, and
marks from the user. It calculates the total and average
marks, determines whether the student has passed or failed,
and identifies the student's performance category.

The project also demonstrates lists, tuples, dictionaries,
sets, shallow copy, deep copy, if-else conditions, for
loops, and while loops.


--------------------------------------------------------
PROJECT STRUCTURE
--------------------------------------------------------

Day1_MiniProject/
|
|-- StudentPerformance.py
|
|-- README.txt


--------------------------------------------------------
CONCEPTS USED
--------------------------------------------------------

1. Numbers
2. Strings
3. Lists
4. Tuples
5. Dictionaries
6. Sets
7. User Input
8. Shallow Copy
9. Deep Copy
10. If-else conditions
11. For loop
12. While loop


--------------------------------------------------------
HOW THE PROJECT WORKS
--------------------------------------------------------


1. ACCEPT STUDENT INFORMATION
------------------------------

The program asks the user to enter the student's name
and age.

Example:

Enter student name: Rutuja
Enter student age: 22

The name is stored as a string and the age is converted
into an integer using int().


2. ACCEPT SUBJECT INFORMATION
------------------------------

The program asks the user to enter three subject names.

Example:

Enter first subject: Python
Enter second subject: SQL
Enter third subject: Java

The subjects are stored inside a tuple.

Example:

("Python", "SQL", "Java")


3. ACCEPT MARKS
---------------

The program asks the user to enter marks for each subject.

Example:

Enter marks for Python: 85
Enter marks for SQL: 72
Enter marks for Java: 90

The marks are stored inside a list.

Example:

[85, 72, 90]


4. CREATE STUDENT DICTIONARY
----------------------------

A dictionary is used to store related student information
using key-value pairs.

Example:

{
    "name": "Rutuja",
    "age": 22,
    "marks": [85, 72, 90]
}


5. CALCULATE TOTAL MARKS
------------------------

A for loop is used to process each mark in the marks list.

The program adds each mark to the total.

Example:

85 + 72 + 90 = 247

Therefore:

Total Marks = 247


6. CALCULATE AVERAGE
--------------------

The average is calculated by dividing the total marks by
the number of subjects.

Example:

247 / 3 = 82.33

Therefore:

Average Marks = 82.33


7. CHECK PASS OR FAIL
---------------------

An if-else condition is used to determine the result.

If the average is greater than or equal to 50:

Result = Pass

Otherwise:

Result = Fail


8. DETERMINE PERFORMANCE
------------------------

The program uses if-elif-else conditions to determine the
performance category.

Average >= 90
    Excellent

Average >= 75
    Very Good

Average >= 50
    Good

Average < 50
    Needs Improvement


9. FIND UNIQUE MARKS
--------------------

The marks list is converted into a set.

A set stores unique values.

Example:

Marks:

[85, 72, 90]

Unique Marks:

{72, 85, 90}


10. SHALLOW COPY
----------------

A shallow copy is created using the copy() method.

Example:

shallow_copy = student_marks.copy()

The project uses nested lists to demonstrate shallow copy.

When a nested value is changed in the shallow copy, the
corresponding nested value in the original data also
changes because the nested object is shared.


11. DEEP COPY
------------

A deep copy is created using copy.deepcopy().

Example:

deep_copy = copy.deepcopy(student_marks)

A deep copy creates independent copies of nested objects.

Therefore, changing a nested value in the deep copy does
not affect the original data.


12. MENU USING WHILE LOOP
-------------------------

The program displays a menu using a while loop.

The menu provides the following options:

1. Display Student Name
2. Display Marks
3. Display Result
4. Display Performance
0. Exit


The while loop continues running until the user selects
option 0.


--------------------------------------------------------
SAMPLE EXECUTION
--------------------------------------------------------

Enter student name: Rutuja
Enter student age: 22

===== STUDENT PERFORMANCE ANALYZER =====

Student Name: Rutuja
Age: 22

Enter first subject: Python
Enter second subject: SQL
Enter third subject: Java

Enter marks for Python: 85
Enter marks for SQL: 72
Enter marks for Java: 90

Subjects: ('Python', 'SQL', 'Java')
Marks: [85, 72, 90]

===== MARKS SUMMARY =====

Total Marks: 247
Average Marks: 82.33333333333333
Result: Pass
Performance: Very Good


===== UNIQUE MARKS =====

Unique Marks: {72, 90, 85}


===== SHALLOW COPY =====

Original: [['Python', 95], ['SQL', 72], ['Java', 90]]

Shallow Copy: [['Python', 95], ['SQL', 72], ['Java', 90]]


===== DEEP COPY =====

Original: [['Python', 85], ['SQL', 72], ['Java', 90]]

Deep Copy: [['Python', 100], ['SQL', 72], ['Java', 90]]


===== MENU =====

1. Display Student Name
2. Display Marks
3. Display Result
4. Display Performance
0. Exit

Enter your choice:


--------------------------------------------------------
HOW TO RUN THE PROJECT
--------------------------------------------------------

Step 1:
Open the Day1_MiniProject folder in your IDE.

Step 2:
Open the StudentPerformance.py file.

Step 3:
Run the Python program.

Step 4:
Enter the student name and age when prompted.

Step 5:
Enter the three subject names.

Step 6:
Enter the marks for each subject.

Step 7:
Review the calculated total, average, result, and
performance.

Step 8:
Use the menu to display different student details.

Step 9:
Enter 0 to exit the program.


--------------------------------------------------------
LEARNING OBJECTIVE
--------------------------------------------------------

After completing this project, learners should be able to:

- Accept input from the user.
- Work with numbers and strings.
- Create and use lists and tuples.
- Store related information using dictionaries.
- Use sets to identify unique values.
- Understand shallow and deep copies.
- Apply if-else and if-elif-else conditions.
- Use for loops to process data.
- Use while loops to repeatedly execute a menu.
- Combine basic Python concepts to build a simple
  interactive application.


--------------------------------------------------------
IMPORTANT NOTE
--------------------------------------------------------

The project is intentionally designed using basic Python
concepts covered in Day 1.

The main purpose is to help learners understand how
different Python concepts can work together in a small
real-world application.


========================================================
                    END OF PROJECT
========================================================