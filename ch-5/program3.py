def factorial(a: int) -> int:
    if a == 0:
        return 1
    else:
        return a * factorial(a - 1)


a = int(input("Enter a number"))
print(factorial(a))
