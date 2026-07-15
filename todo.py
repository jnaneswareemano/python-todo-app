tasks = []

while True:
    print("\n--- TODO LIST ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        if len(tasks) == 0:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            number = int(input("Enter task number to delete: "))

            if number <= len(tasks):
                removed_task = tasks.pop(number - 1)
                print(f"Deleted: {removed_task}")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid option!")