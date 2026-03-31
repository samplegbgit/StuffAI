def save_task(task):
    with open("../data/tasks.txt", "a") as file:
        file.write(task + "\n")

def load_tasks():
    try:
        with open("../data/tasks.txt", "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []