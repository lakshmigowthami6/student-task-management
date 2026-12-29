
tasks = []

def add_task(task_name):
    task = {
        "id": len(tasks) + 1,
        "name": task_name,
        "status": "Pending"
    }
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nTask List:")
        for task in tasks:
            print(
                "ID:", task["id"],
                "| Name:", task["name"],
                "| Status:", task["status"]
            )

def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("Task deleted successfully!")
            return

    print("Task not found.")
