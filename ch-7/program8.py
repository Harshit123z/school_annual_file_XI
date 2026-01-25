def minimum(x: list) -> int:
    for i in range(0, len(x) // 2):
        a = x[0]
        if x[i] > a:
            a = x[i]
    for i in range(len(x) // 2, len(x)):
        b = x[len(x) - 1]
        if x[i] > a:
            b = x[i]
    if a < b:
        return a
    return b


a = list(input("Enter a list: ").split())
print(minimum(a))
