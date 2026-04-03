tasks = []
FILE = "tasks.txt"

def load_tasks():
    try:
        with open(FILE, "r") as f:
            # .splitlines() turns each line of the file into an item in a list
            return f.read().splitlines()
    except FileNotFoundError:
        # If it's the first time running, the file won't exist yet
        return []

def save_tasks(tasks_list):
    with open(FILE, "w") as f:
        for task in tasks_list:
            f.write(task + "\n")
def add_task(tasks_list):
    task = input("Enter task: ")
    tasks_list.append(task)
    print("Task added.")

def show_tasks(tasks_list):
    if not tasks_list:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks_list, start=1):
            print(f"{i}. {task}")

def delete_task(tasks_list):
    show_tasks(tasks_list)
    index = int(input("Delete which number? ")) - 1
    if 0 <= index < len(tasks_list):
        removed = tasks_list.pop(index)
        print(f"Removed: {removed}")
    else:
        print("Invalid index")
def clear_tasks(tasks_list):
    confirm = input("Are you sure you want to clear all tasks? (y/n): ").lower()
    if confirm == 'y':
        tasks_list.clear()
        print("All tasks cleared.")

