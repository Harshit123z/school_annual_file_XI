def count_string(a: str) -> int:
    count = 0
    for i in a.lower():
        if i in ("aeiou"):
            count += 1
    print(count)


a = input("Enter string: ")
count_string(a)
