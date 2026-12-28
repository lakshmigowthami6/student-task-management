
let tasks = JSON.parse(localStorage.getItem("tasks")) || [];

// Save tasks in browser storage
function saveTasks() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
}

// Create a new task
function addTask() {
    let id = document.getElementById("taskId").value;
    let name = document.getElementById("taskName").value;

    if (id === "" || name.trim() === "") {
        alert("Please enter Task ID and Task Name");
        return;
    }

    if (tasks.some(task => task.id === id)) {
        alert("Task ID already exists!");
        return;
    }

    let task = {
        id: id,
        name: name.trim(),
        status: "Pending"
    };

    tasks.push(task);

    saveTasks();
    displayTasks();

    document.getElementById("taskId").value = "";
    document.getElementById("taskName").value = "";
}

// Display all tasks
function displayTasks() {
    let table = document.getElementById("taskTable");

    table.innerHTML = "";

    tasks.forEach((task, index) => {
        let row = `
            <tr>
                <td>${task.id}</td>
                <td>${task.name}</td>
                <td class="status">${task.status}</td>
                <td>
                    <button onclick="updateStatus(${index})">
                        Update Status
                    </button>
                </td>
            </tr>
        `;

        table.innerHTML += row;
    });
}

// Update task status
function updateStatus(index) {
    if (tasks[index].status === "Pending") {
        tasks[index].status = "Completed";
    } else {
        tasks[index].status = "Pending";
    }

    saveTasks();
    displayTasks();
}

// Load tasks when website opens
displayTasks();
