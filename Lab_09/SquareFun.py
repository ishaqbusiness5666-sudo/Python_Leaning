def printSqaure():
    lists =[]
    for i in range(1,8):
        square = i**2
        lists.append(square)
    return lists
square = printSqaure()
print("Square numbers:", square)