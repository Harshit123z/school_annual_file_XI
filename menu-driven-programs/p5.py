while True:
    print("\n--- Temp Converter ---")
    print("1. C to F\n2. F to C\n3. C to K\n4. Exit")
    choice = input("Choice: ")
    if choice == '4':
        break
    temp = float(input("Enter value: "))
    if choice == '1':
        print(f"Result: {(temp * 9/5) + 32}")
    elif choice == '2':
        print(f"Result: {(temp - 32) * 5/9}")
    elif choice == '3':
        print(f"Result: {temp + 273.15}")
