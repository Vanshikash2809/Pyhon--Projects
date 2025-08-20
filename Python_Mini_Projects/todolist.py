def show_tasks():
    try:
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()
            if not tasks:
                print("No tasks yet.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("No tasks yet.")

def add_task(task):
    with open("tasks.txt", "a") as f:
        f.write(task + "\n")
    print("Task added!")

while True:
    print("\n1. Show Tasks\n2. Add Task\n3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        show_tasks()
    elif choice == "2":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "3":
        break
    else:
        print("Invalid choice!")
