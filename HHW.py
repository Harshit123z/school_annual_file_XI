def display_menu():
    print("\n---Student Management System ---")
    print("1. Add student")
    print("2. View all student")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")


def main():
    students = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            s_id = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            age = input("Enter Student Age: ")
            grade = input("Enter Student Grade: ")
            student = {
                "id": s_id,
                "name": name,
                "age": age,
                "grade": grade
            }
            students.append(student)
            print("Student added successfully!")

        elif choice == '2':
            if not students:
                print("\nNo records found.")
            else:
                print("\n--- Student Records ---")
                for s in students:
                    print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']}")

        elif choice == '3':
            search_id = input("Enter Student ID to search: ")
            found = False
            for s in students:
                if s['id'] == search_id:
                    print(f"\nRecord Found: ID: {s['id']}, Name: {s['name']}, Grade: {s['grade']}")
                    found = True
                    break
            if not found:
                print("Student not found.")
        elif choice == '4':
            update_id = input("Enter Student ID to update: ")
            for s in students:
                if s['id'] == update_id:
                    print("Enter new details (leave blank to keep current):")
                    new_name = input(f"New Name ({s['name']}): ")
                    new_age = input(f"New Age ({s['age']}): ")
                    new_grade = input(f"New Grade ({s['grade']}): ")

                    if new_name: s['name'] = new_name
                    if new_age: s['age'] = new_age
                    if new_grade: s['grade'] = new_grade
                    
                    print("Record updated successfully!")
                    break
            else:
                print("Student ID not found.")

        elif choice == '5':
            del_id = input("Enter Student ID to delete: ")
            for i in range(len(students)):
                if students[i]['id'] == del_id:
                    del students[i]
                    print("Student record deleted.")
                    break
            else:
                print("Student ID not found.")
        elif choice == '6':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
