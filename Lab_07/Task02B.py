start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for num in range(start, end + 1):
    if num % 2 == 0:
        if num % 4 == 0:
            print(num, "is Even and divisible by 4")
        else:
            print(num, "is Even but not divisible by 4")
    else:
        if num % 3 == 0:
            print(num, "is Odd and divisible by 3")
        else:
            print(num, "is Odd but not divisible by 3")