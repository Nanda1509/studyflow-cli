import json
import os

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(task):
    if not task:
        raise ValueError("Task cannot be empty")
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)

def list_tasks():
    tasks = load_tasks()
    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "✘"
        print(f"{i} - {t['task']} [{status}]")

def complete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
    else:
        raise IndexError("Invalid index")

def remove_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    else:
        raise IndexError("Invalid index")

if __name__ == "__main__":
    while True:
        print("\n1. Add | 2. List | 3. Done | 4. Remove | 5. Exit")
        choice = input("Choose: ")

        try:
            if choice == "1":
                task = input("Task: ")
                add_task(task)
            elif choice == "2":
                list_tasks()
            elif choice == "3":
                i = int(input("Index: "))
                complete_task(i)
            elif choice == "4":
                i = int(input("Index: "))
                remove_task(i)
            elif choice == "5":
                break
            else:
                print("Invalid option")
        except Exception as e:
            print(f"Error: {e}")