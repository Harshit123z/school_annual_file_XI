def remove_i(a: str) -> str:
    b = []
    for i in a:
        if i != "i":
            b.append(i)
    return "".join(b)


a = input("Enter text: ")
print(remove_i(a))
