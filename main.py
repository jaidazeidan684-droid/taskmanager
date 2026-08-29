import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def display_menu():
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Exit")


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    task = {"id": next_id(tasks), "title": title, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{title}' added with ID {task['id']}.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")
    for task in tasks:
        status = "Done" if task["completed"] else "Pending"
        print(f"[{task['id']}] {task['title']} - {status}")


def get_task_id_input(prompt="Enter task ID: "):
    raw_id = input(prompt).strip()
    try:
        return int(raw_id)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None


def update_task(tasks):
    task_id = get_task_id_input("Enter the ID of the task to update: ")
    if task_id is None:
        return

    task = find_task(tasks, task_id)
    if task is None:
        print(f"No task found with ID {task_id}.")
        return

    new_title = input(f"Enter new title (current: '{task['title']}'): ").strip()
    if not new_title:
        print("Task title cannot be empty. Update cancelled.")
        return

    task["title"] = new_title
    save_tasks(tasks)
    print(f"Task {task_id} updated.")


def delete_task(tasks):
    task_id = get_task_id_input("Enter the ID of the task to delete: ")
    if task_id is None:
        return

    task = find_task(tasks, task_id)
    if task is None:
        print(f"No task found with ID {task_id}.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print(f"Task {task_id} deleted.")


def complete_task(tasks):
    task_id = get_task_id_input("Enter the ID of the task to mark complete: ")
    if task_id is None:
        return

    task = find_task(tasks, task_id)
    if task is None:
        print(f"No task found with ID {task_id}.")
        return

    task["completed"] = True
    save_tasks(tasks)
    print(f"Task {task_id} marked as complete.")


def main():
    tasks = load_tasks()
    running = True

    while running:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            running = False
        else:
            print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
