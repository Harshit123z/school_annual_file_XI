balance = 1000
while True:
    print(f"\nBalance: ${balance}")
    print("1. Deposit\n2. Withdraw\n3. Exit")
    choice = input("Choice: ")

    if choice == '1':
        balance += float(input("Amount: "))
    elif choice == '2':
        amt = float(input("Amount: "))
        if amt <= balance:
            balance -= amt
        else:
            print("Insufficient funds")
    elif choice == '3':
        break
