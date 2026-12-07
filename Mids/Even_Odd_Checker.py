# Your task: Write a Python program that:
# 1. Takes an integer from the user.
# 2. Checks whether the number is even or odd.
# 3. Prints the result.
def number_chink(num):
    if(num%2==0):
        return f" The {num} is Even"
    else:
        return f"The {num} is Odd"
while(True):
    num=input("Enter a Number : ")
    print("write stop for stop")
    try:
        if(num=="stop"):
            break
        number=int(num)
        result =number_chink(number)
        print(result)
    except ValueError:
        print("Inviladed Input")
        continue