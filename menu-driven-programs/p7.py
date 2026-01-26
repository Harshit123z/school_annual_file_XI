while True:
    text = input("\nEnter a string (or 'exit'): ")
    if text.lower() == 'exit':
        break

    print("1. Uppercase\n2. Lowercase\n3. Reverse\n4. Length")
    c = input("Choice: ")
    if c == '1':
        print(text.upper())
    elif c == '2':
        print(text.lower())
    elif c == '3':
        print(text[::-1])
    elif c == '4':
        print(len(text))
