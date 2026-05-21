"""
Personal Task Tracker
=====================

This is a small utility script you can run from the terminal to keep track of
simple tasks. It is intentionally beginner-friendly, but it still behaves like
a real script: it accepts user input, stores data in a file, and uses functions
to keep the code organized.

How to run this file locally
----------------------------

1. Open a terminal.
2. Move into this project folder:

   cd /Users/parispapi/Documents/DevProjects/python/python-basics

3. Run the script with Python:

   python3 task_tracker.py

What happens when the program runs
----------------------------------

Python starts at the bottom of the file where it sees:

    if __name__ == "__main__":
        main()

That line calls the main() function.

The main() function is the "control center" of this script:

1. It loads saved tasks from tasks.json.
2. It shows a menu.
3. It asks the user what they want to do.
4. It calls another function based on the user's choice.
5. It saves changes back to tasks.json when needed.
6. It repeats until the user chooses to quit.

How to modify this safely while learning
----------------------------------------

- Start by changing printed text, like menu labels or messages.
- Then try adding one new field to a task, such as "priority".
- Change one function at a time, then run the file again.
- If something breaks, read the error from top to bottom and look for the line
  number that points into this file.
- You can delete tasks.json if you want to reset your saved task data.
"""

import json
from pathlib import Path


# This constant stores the filename where tasks will be saved.
#
# A "constant" in Python is just a normal variable written in ALL_CAPS by
# convention. It tells other programmers: "This value is important and probably
# should not be changed while the program is running."
TASKS_FILE = Path("tasks.json")


def load_tasks():
    """
    Load tasks from the JSON file.

    JSON is a common format for storing simple data. It looks a lot like Python
    dictionaries and lists, which makes it friendly for this kind of project.

    This function always returns a list.
    - If tasks.json exists, we read tasks from it.
    - If tasks.json does not exist yet, we return an empty list.
    """

    if not TASKS_FILE.exists():
        return []

    with TASKS_FILE.open("r", encoding="utf-8") as file:
        tasks = json.load(file)

    return tasks


def save_tasks(tasks):
    """
    Save the current task list to the JSON file.

    The "tasks" parameter is expected to be a list of dictionaries.

    Example:
    [
        {"title": "Study Python functions", "done": False},
        {"title": "Push project to GitHub", "done": True}
    ]
    """

    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def show_menu():
    """
    Print the menu options.

    This function does not return anything. Its only job is to display text.
    Functions like this are useful because they keep main() cleaner.
    """

    print()
    print("Personal Task Tracker")
    print("---------------------")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Mark a task complete")
    print("4. Delete a task")
    print("5. Quit")
    print()


def view_tasks(tasks):
    """
    Display every task in the list.

    Each task is a dictionary. For example:

    {"title": "Apply to Anthropic", "done": False}

    We use enumerate() because it gives us two things while looping:
    - the position number of the task
    - the task dictionary itself
    """

    if not tasks:
        print("No tasks yet. Add one to get started.")
        return

    print("Your tasks:")

    for index, task in enumerate(tasks, start=1):
        if task["done"]:
            status = "done"
        else:
            status = "open"

        print(f"{index}. [{status}] {task['title']}")


def add_task(tasks):
    """
    Ask the user for a task title, then add a new task dictionary to the list.

    The list starts in main(), then gets passed into this function. When we call
    tasks.append(...), we are changing that same list.
    """

    title = input("What task do you want to add? ").strip()

    if title == "":
        print("Task title cannot be empty.")
        return

    new_task = {
        "title": title,
        "done": False,
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added.")


def mark_task_complete(tasks):
    """
    Mark one task as complete.

    User input comes in as text, even when the user types a number. That is why
    this function converts the input with int().

    We also check for invalid input so the program does not crash when someone
    types something unexpected.
    """

    view_tasks(tasks)

    if not tasks:
        return

    task_number_text = input("Which task number did you finish? ").strip()

    if not task_number_text.isdigit():
        print("Please type a task number.")
        return

    task_number = int(task_number_text)
    task_index = task_number - 1

    if task_index < 0 or task_index >= len(tasks):
        print("That task number does not exist.")
        return

    tasks[task_index]["done"] = True
    save_tasks(tasks)
    print("Task marked complete.")


def delete_task(tasks):
    """
    Delete one task from the list.

    The del keyword removes an item from a list by its index.

    This function has similar validation to mark_task_complete() because both
    functions ask the user to choose an existing task number.
    """

    view_tasks(tasks)

    if not tasks:
        return

    task_number_text = input("Which task number do you want to delete? ").strip()

    if not task_number_text.isdigit():
        print("Please type a task number.")
        return

    task_number = int(task_number_text)
    task_index = task_number - 1

    if task_index < 0 or task_index >= len(tasks):
        print("That task number does not exist.")
        return

    deleted_task = tasks[task_index]
    del tasks[task_index]
    save_tasks(tasks)
    print(f"Deleted: {deleted_task['title']}")


def main():
    """
    Run the task tracker.

    This function controls the program loop. A loop is useful here because the
    user may want to do several things before quitting.
    """

    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Please choose a number from 1 to 5.")


# This is a common Python pattern.
#
# It means:
# "Only run main() when this file is executed directly."
#
# Later, if another Python file imports this file, main() will not run
# automatically. That makes the functions reusable.
if __name__ == "__main__":
    main()
