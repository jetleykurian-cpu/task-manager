from manager import TaskManager

def main():
    manager = TaskManager()

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            priority = input("Priority (high/medium/low): ").strip().lower()
            due_date = input("Due date (or press Enter to skip): ").strip()
            if due_date == "":
                due_date = None

            if priority not in ["high", "medium", "low"]:
                print("Invalid priority.  Defaulting it to medium. ")
                priority = "medium"
            manager.add_task(title, priority, due_date)
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            manager.view_tasks()
            try:
                index = int(input("Task number to completed: "))
                manager.complete_task(index)
            except ValueError:
                print("Please enter a valid number")

        elif choice == "4":
            manager.view_tasks()
            try:
                index = int(input("Task number to delete: "))
                manager.delete_task(index)
            except ValueError:
                print("Please enter a valid number")
        
        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
