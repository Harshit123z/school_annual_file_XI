def prime(a: int) -> list:
    x = []
    if a == 2:
        return x.append(2)
    elif a > 2:
        for i in range(2, a):
            if check_prime(i) == True:
                x.append(i)
    return x


def check_prime(a: int) -> bool:
    for i in range(2, a // 2 + 1):
        if a % i == 0:
            return False
    return True


a = int(input("Enter the number: "))
print(f"No of prime numbers: {len(prime(a))}, list of prime numbers: {prime(a)}")
