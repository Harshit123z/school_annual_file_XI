todo_list = []
while True:
    print("\n--- To-Do List ---")
    print("1. View\n2. Add Task\n3. Remove Task\n4. Exit")
    choice = input("Select: ")

    if choice == '1':
        print(todo_list)
    elif choice == '2':
        todo_list.append(input("Enter task: "))
    elif choice == '3':
        task = input("Task to remove: ")
    if task in todo_list:
        todo_list.remove(task)
    elif choice == '4':
        break
