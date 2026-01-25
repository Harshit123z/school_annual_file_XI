def mean(a: list) -> int:
    b = 0
    for i in a:
        b += int(i)
    return b / len(a)


a = list(input("Enter the list (Give space between each element of list): ").split())
print(mean(a))
