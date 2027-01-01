
assignments = []

VALID_PRIORITIES = ["High", "Medium", "Low"]


def assign_task(task_id, student_name):
    if not task_id.strip() or not student_name.strip():
        print("Task ID and Student Name cannot be empty.")
        return

    for assignment in assignments:
        if assignment["task_id"] == task_id:
            print("Task ID already exists.")
            return

    assignment = {
        "task_id": task_id,
        "student_name": student_name,
        "priority": "Medium"
    }

    assignments.append(assignment)
    print("Task assigned successfully!")


def set_priority(task_id, priority):
    if priority not in VALID_PRIORITIES:
        print("Invalid priority! Choose High, Medium, or Low.")
        return

    for assignment in assignments:
        if assignment["task_id"] == task_id:
            assignment["priority"] = priority
            print("Task priority updated successfully!")
            return

    print("Task assignment not found.")


def view_assignments():
    if not assignments:
        print("No task assignments available.")
        return

    print("\nTask Assignments:")

    priority_order = {"High": 1, "Medium": 2, "Low": 3}

    sorted_assignments = sorted(
        assignments,
        key=lambda x: priority_order[x["priority"]]
    )

    for assignment in sorted_assignments:
        print(
            "Task ID:", assignment["task_id"],
            "| Student:", assignment["student_name"],
            "| Priority:", assignment["priority"]
        )


while True:
    print("\n===== Student Task Management =====")
    print("1. Assign Task")
    print("2. Set Priority")
    print("3. View Assignments")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task_id = input("Enter Task ID: ")
        student_name = input("Enter Student Name: ")
        assign_task(task_id, student_name)

    elif choice == "2":
        task_id = input("Enter Task ID: ")
        priority = input("Enter Priority (High/Medium/Low): ")
        set_priority(task_id, priority)

    elif choice == "3":
        view_assignments()

    elif choice == "4":
        print("Exiting Task Management System.")
        break

    else:
        print("Invalid choice! Try again.")
