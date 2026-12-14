start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for i in range(start, end + 1):
    for j in range(start, end + 1):
        if j % 3 == 0:
            continue
        if j > 12:
            break
        print(i, j, sep="-", end="\t")
    print()