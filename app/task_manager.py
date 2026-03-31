from utils.file_handler import save_task, load_tasks

def add_task(task):
    save_task(task)
    print("Task added!")

def view_tasks():
    tasks = load_tasks()
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")