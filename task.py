tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\n📭 No tasks available!")
    else:
        print("\n========== YOUR TASKS ==========")
        for i, t in enumerate(tasks):
            status = "✔ Done" if t["done"] else "❌ Not Done"
            print(f"{i+1}. {t['task']} [{status}]")
        print(f"\nTotal Tasks: {len(tasks)}")
        print("================================")

while True:
    print("\n====== TO-DO LIST MENU ======")
    print("1. Add Task(s)")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Edit Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        user_input = input("Enter tasks (comma separated): ")
        task_list = user_input.split(",")

        for t in task_list:
            tasks.append({"task": t.strip(), "done": False})

        print(f"✅ {len(task_list)} task(s) added successfully!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        try:
            show_tasks()
            num = int(input("Enter task number to mark as done: "))
            if 1 <= num <= len(tasks):
                tasks[num-1]["done"] = True
                print("🎉 Task marked as done!")
            else:
                print("⚠️ Invalid number!")
        except:
            print("❌ Please enter a valid number!")

    elif choice == "4":
        try:
            show_tasks()
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                tasks.pop(num-1)
                print("🗑️ Task deleted!")
            else:
                print("⚠️ Invalid number!")
        except:
            print("❌ Please enter a valid number!")

    elif choice == "5":
        try:
            show_tasks()
            num = int(input("Enter task number to edit: "))
            if 1 <= num <= len(tasks):
                new_task = input("Enter new task: ")
                tasks[num-1]["task"] = new_task
                print("✏️ Task updated!")
            else:
                print("⚠️ Invalid number!")
        except:
            print("❌ Please enter a valid number!")

    elif choice == "6":
        print("👋 Exiting... Bye!")
        break

    else:
        print("❌ Invalid choice! Try again.")
