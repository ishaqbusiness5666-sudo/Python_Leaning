balance = int(input("enter your balance :"))
while True:
    if balance <= 9000:
        continue
    else:
        balance = balance + 999.99
        print("Balance is", balance)
        break