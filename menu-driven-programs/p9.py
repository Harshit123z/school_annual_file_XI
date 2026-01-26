import math
while True:
    print("\n--- Sequences ---")
    print("1. Factorial\n2. Fibonacci\n3. Exit")
    choice = input("Choice: ")
    if choice == '3':
        break

    n = int(input("Enter N: "))
    if choice == '1':
        print(math.factorial(n))
    elif choice == '2':
        a, b = 0, 1
        for _ in range(n):
            print(a, end=" ")
            a, b = b, a + b
