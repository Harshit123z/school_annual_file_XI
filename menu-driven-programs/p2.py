while True:
    print("\n--- Area Calculator ---")
    print("1. Circle\n2. Rectangle\n3. Triangle\n4. Exit")
    choice = input("Select a shape: ")

    if choice == '1':
        r = float(input("Enter radius: "))
        print(f"Area: {3.14159 * r**2}")
    elif choice == '2':
        l, w = float(input("Length: ")), float(input("Width: "))
        print(f"Area: {l * w}")
    elif choice == '3':
        b, h = float(input("Base: ")), float(input("Height: "))
        print(f"Area: {0.5 * b * h}")
    elif choice == '4':
        break
    else:
        print("Invalid selection.")
