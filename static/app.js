const taskListEl = document.getElementById("task-list");
const taskTemplate = document.getElementById("task-item-template");
const form = document.getElementById("task-form");
const filter = document.getElementById("filter");

let currentFilter = "all";

function queryStringFromFilter(value) {
  if (value === "open") return "?done=false";
  if (value === "done") return "?done=true";
  return "";
}

function formatDate(iso) {
  return new Date(iso).toLocaleString();
}

function renderEmpty() {
  taskListEl.innerHTML = '<li class="empty">No tasks yet. Add your first one.</li>';
  updateSummary([]);
}

function renderSummary(tasks) {
  const summaryContainer = document.getElementById("summary-container");
  if (tasks.length === 0) {
    summaryContainer.style.display = "none";
  } else {
    summaryContainer.style.display = "flex";

    const doneCountEl = document.getElementById("done-count");
    const openCountEl = document.getElementById("open-count");
    const lowPriorityCountEl = document.getElementById("low-priority-count");
    const mediumPriorityCountEl = document.getElementById("medium-priority-count");
    const highPriorityCountEl = document.getElementById("high-priority-count");

    let doneCount = 0;
    let openCount = 0;
    let lowPriorityCount = 0;
    let mediumPriorityCount = 0;
    let highPriorityCount = 0;

    tasks.forEach((task) => {
      if (task.done) {
        doneCount++;
      } else {
        openCount++;
      }

      switch (task.priority) {
        case "low":
          lowPriorityCount++;
          break;
        case "medium":
          mediumPriorityCount++;
          break;
        case "high":
          highPriorityCount++;
          break;
      }
    });

    doneCountEl.textContent = doneCount;
    openCountEl.textContent = openCount;
    lowPriorityCountEl.textContent = lowPriorityCount;
    mediumPriorityCountEl.textContent = mediumPriorityCount;
    highPriorityCountEl.textContent = highPriorityCount;
  }
}

function updateSummary(tasks) {
  renderSummary(tasks);
}

function renderTask(task) {
  const item = taskTemplate.content.firstElementChild.cloneNode(true);
  const priorityEl = item.querySelector(".priority");
  const dateEl = item.querySelector(".date");
  const titleEl = item.querySelector("h3");
  const descEl = item.querySelector(".description");
  const toggleBtn = item.querySelector(".toggle");
  const deleteBtn = item.querySelector(".delete");

  priorityEl.textContent = task.priority;
  priorityEl.classList.add(task.priority);
  dateEl.textContent = `Created: ${formatDate(task.created_at)}`;
  titleEl.textContent = task.done ? `${task.title} (done)` : task.title;
  descEl.textContent = task.description || "No description";
  toggleBtn.textContent = task.done ? "Mark open" : "Mark done";

  toggleBtn.addEventListener("click", async () => {
    await fetch(`/api/tasks/${task.id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ done: !task.done }),
    });
    await loadTasks();
  });

  deleteBtn.addEventListener("click", async () => {
    await fetch(`/api/tasks/${task.id}`, { method: "DELETE" });
    await loadTasks();
  });

  return item;
}

async function loadTasks() {
  const query = queryStringFromFilter(currentFilter);
  const response = await fetch(`/api/tasks${query}`);
  const tasks = await response.json();
  taskListEl.innerHTML = "";

  if (!tasks.length) {
    renderEmpty();
    return;
  }

  tasks.forEach((task) => {
    taskListEl.appendChild(renderTask(task));
  });

  updateSummary(tasks);
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const formData = new FormData(form);

  const payload = {
    title: formData.get("title"),
    description: formData.get("description") || "",
    priority: formData.get("priority"),
  };

  await fetch("/api/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  form.reset();
  document.getElementById("priority").value = "medium";
  await loadTasks();
});

filter.addEventListener("change", async (event) => {
  currentFilter = event.target.value;
  await loadTasks();
});

loadTasks();
