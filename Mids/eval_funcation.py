user_input = input("enter a number: ")
try:
    user_input2 = eval(user_input)
    print(type(user_input2))
except ValueError:
    print(type(user_input))