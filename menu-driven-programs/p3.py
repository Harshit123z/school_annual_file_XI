while True:
    print("\n--- Number Checker ---")
    print("1. Even/Odd\n2. Positive/Negative\n3. Prime Check\n4. Exit")
    choice = input("Choice: ")
    if choice == '4':
        break

    n = int(input("Enter number: "))
    if choice == '1':
        print("Even" if n % 2 == 0 else "Odd")
    elif choice == '2':
        print("Positive" if n > 0 else "Negative" if n < 0 else "Zero")
    elif choice == '3':
        is_prime = n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))
        print("Prime" if is_prime else "Not Prime")
