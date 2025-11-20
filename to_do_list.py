todo_list = []

def add_task(task):
    todo_list.append({"task": task, "done": False})
    print("Task added!")

def remove_task(num):
    if 1 <= num <= len(todo_list):
        todo_list.pop(num - 1)
        print("Task removed!")
    else:
        print("Invalid task number!")

def view_tasks():
    if not todo_list:
        print("No tasks in the list.")
    else:
        print("\nYour To-Do List:")
        for i, item in enumerate(todo_list, start=1):
            status = "[✔]" if item["done"] else "[ ]"
            print(f"{i}. {status} {item['task']}")
        print()

def mark_done(num):
    if 1 <= num <= len(todo_list):
        todo_list[num - 1]["done"] = True
        print("Task marked as done!")
    else:
        print("Invalid task number!")

def mark_undone(num):
    if 1 <= num <= len(todo_list):
        todo_list[num - 1]["done"] = False
        print("Task marked as not done!")
    else:
        print("Invalid task number!")

def main():
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Mark Task as Done")
        print("5. Mark Task as Not Done")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            task = input("Enter the task: ")
            add_task(task)

        elif choice == '2':
            view_tasks()
            if todo_list:
                num = int(input("Enter task number to remove: "))
                remove_task(num)

        elif choice == '3':
            view_tasks()

        elif choice == '4':
            view_tasks()
            if todo_list:
                num = int(input("Enter task number to mark as done: "))
                mark_done(num)

        elif choice == '5':
            view_tasks()
            if todo_list:
                num = int(input("Enter task number to mark as not done: "))
                mark_undone(num)

        elif choice == '6':
            print("Exiting the app... Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")

main()
