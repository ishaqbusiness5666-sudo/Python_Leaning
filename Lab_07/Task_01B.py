name = input("Enter student name: ")
total = 0
count = 0

while True:
    marks = float(input("Enter marks (-1 to stop): "))
    if marks == -1:
        break
    if marks >= 0 and marks <= 100:
        total = total + marks
        count = count + 1
        if marks >= 50:
            print("This subject: Pass")
        else:
            print("This subject: Fail")
    else:
        print("Invalid marks! Enter 0 to 100.")

if count > 0:
    average = total / count
else:
    average = 0

print("\nStudent Report")
print("Name:\t", name)
print("Total:\t", total)
print("Subjects:\t", count)
print("Average:\t", average)