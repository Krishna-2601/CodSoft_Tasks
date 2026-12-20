import json

FILE_NAME = "tasks.json"
tasks = []


def load_tasks():
    # get old tasks from the file
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            tasks.clear()
            tasks.extend(data)
    except (FileNotFoundError, json.JSONDecodeError):
        pass  # no file yet, so start with an empty list


def save_tasks():
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)


def show_tasks():
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n--- To-Do List ---")
    for num, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        print(f"{num}. {task['title']} - {status}")


def get_task_number(msg):
    # takes a number and returns the index, or None if it's wrong
    try:
        num = int(input(msg))
    except ValueError:
        print("Please enter a valid number.")
        return None

    if 1 <= num <= len(tasks):
        return num - 1  # lists start from 0
    print("Invalid task number.")
    return None


def add_task():
    title = input("Enter a task: ").strip()

    if not title:
        print("Task cannot be empty.")
        return

    tasks.append({"title": title, "completed": False})
    save_tasks()
    print("Task added successfully.")


def update_task():
    show_tasks()
    if not tasks:
        return

    index = get_task_number("Enter the task number to update: ")
    if index is None:
        return

    new_title = input("Enter the new title: ").strip()
    if not new_title:
        print("Task cannot be empty.")
        return

    tasks[index]["title"] = new_title
    save_tasks()
    print("Task updated successfully.")


def complete_task():
    show_tasks()
    if not tasks:
        return

    index = get_task_number("Enter the task number to mark complete: ")
    if index is None:
        return

    tasks[index]["completed"] = True
    save_tasks()
    print("Task marked as complete.")


def delete_task():
    show_tasks()
    if not tasks:
        return

    index = get_task_number("Enter the task number to delete: ")
    if index is None:
        return

    removed = tasks.pop(index)
    save_tasks()
    print(f"Deleted: {removed['title']}")


def main():
    load_tasks()

    while True:
        print("\n=== To-Do List Menu ===")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Update a task")
        print("4. Complete a task")
        print("5. Delete a task")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            update_task()
        elif choice == "4":
            complete_task()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1 to 6.")


if __name__ == "__main__":
    main()