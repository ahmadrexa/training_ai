from utils import add_task, show_tasks, delete_task, clear_tasks, load_tasks, save_tasks

def main():
    # 1. LOAD at start
    tasks = load_tasks()
    
    while True:
        command = input("\nadd / show / delete / clear / quit: ").lower()

        if command == "add":
            add_task(tasks) # Pass the list to the function
            save_tasks(tasks) # 2. SAVE after change
        elif command == "show":
            show_tasks(tasks)
        elif command == "delete":
            delete_task(tasks)
            save_tasks(tasks) # 2. SAVE after change
        elif command == "clear":
            clear_tasks(tasks)
            save_tasks(tasks) # 2. SAVE after change
        elif command == "quit":
            print("Goodbye!")
            break
        else:
            print("Invalid command")

if __name__ == "__main__":
    main()