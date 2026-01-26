rates = {"USD": 1.0, "EUR": 0.92, "INR": 83.0}
while True:
    print("\n--- Currency (Base USD) ---")
    print("1. USD to EUR\n2. USD to INR\n3. Exit")
    choice = input("Choice: ")
    if choice == '3':
        break
    amt = float(input("Enter USD amount: "))
    if choice == '1':
        print(f"EUR: {amt * rates['EUR']}")
    elif choice == '2':
        print(f"INR: {amt * rates['INR']}")
