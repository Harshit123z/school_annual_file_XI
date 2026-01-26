while True:
    print("\n--- Grade Calc ---")
    print("1. Calculate Grade\n2. Exit")
    if input("Choice: ") == '2':
        break

    marks = [int(x)
             for x in input("Enter 3 marks (space separated): ").split()]
    avg = sum(marks) / len(marks)

    if avg >= 90:
        grade = 'A'
    elif avg >= 75:
        grade = 'B'
    elif avg >= 50:
        grade = 'C'
    else:
        grade = 'F'
    print(f"Average: {avg}, Grade: {grade}")
