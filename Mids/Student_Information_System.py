# Write a Python program that:
# 1. Asks the user to enter their full name.
# 2. Asks for their age.
# 3. Asks for their university name.
# 4. Asks for their degree program.
# 5. Prints all information in a well-formatted output.
def Info_Print(FullName,Age,University,program):
    print("----Student infomation----")
    print("Student Name is :",FullName)
    print("Student Age is :",Age)
    print("Student University is:",University)
    print("Student program is :",program)    

FullName = input("Enter Your Full Name : ")
Age= int(input("Enter Your Age : "))
University= input("Enter Your University Name : ")
Program =input("Enter Your Program in University : ")
Info_Print(FullName,Age,University,Program)