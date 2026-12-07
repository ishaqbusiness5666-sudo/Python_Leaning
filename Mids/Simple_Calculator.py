# Ask the user for the first number.
# Ask for an operator (+, -, *, /).
# Ask for the second number.
# Perform the selected calculation.
# Display the result.
# Handle invalid operators.
# Handle division by zero.
def operator_validations(operator):
    if(not(operator == "*" or operator == "/" or operator == "+" or operator == "-")):
        return f"{operator} is not a operator using these \"+\" \"-\" \"/\" \"*\" "
def cal(firstNum,operator,secodNum):
    if(operator=="+"):
        return f"The Sum of these two number is :{firstNum+secodNum}"
    elif(operator=="-"):
        return f"The subtraction of these two number is :{firstNum-secodNum}"
    elif(operator=="*"):
        return f"The multiplication of these two number is :{firstNum*secodNum}"
    elif(operator=="/"):
        return f"The division of these two number is :{firstNum/secodNum}"
print("write \"ctrl + C\" for exit")
while(True):
    try:
        first_num=int(input("Enter the first Number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue
    operator=input("Enter Operator: ")
    validation = operator_validations(operator)
    if(type(validation)==str):
        print(validation)
        continue
    try:
        second_num=int(input("Enter the second Number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue
    result = cal(first_num,operator,second_num)
    print(result)
