# Task 1: Student Marks & Grade Report
# Ask the user for a student's name and course marks, calculate the average/percentage, assign a grade or status (Pass/Fail or A/B/C), and print a neat summary using \n or \t.
name = input("Enter student name: ")
subjects = int(input("Enter number of subjects: "))
total = 0

for i in range(1, subjects + 1):
    marks = float(input("Enter marks for subject " + str(i) + ": "))
    if marks >= 0 and marks <= 100:
        total = total + marks
    else:
        print("Invalid marks! Counted as 0.")

average = total / subjects

if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("\nStudent Report")
print("Name:\t", name)
print("Total:\t", total)
print("Average:\t", average)
print("Grade:\t", grade)
