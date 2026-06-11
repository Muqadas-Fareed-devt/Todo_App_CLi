# DecodeLabs CLI To-Do List

A simple, interactive command-line task manager built in Python. Organize your daily tasks with features like bulk-adding, filtering, editing, and status tracking — all from your terminal.

---

## Features

| Feature | Description |
|---------|-------------|
| **Add Tasks** | Add tasks one-by-one or in bulk mode |
| **View Tasks** | View all, pending, or completed tasks with clean formatting |
| **Mark Complete** | Toggle task status to completed with a visual checkmark |
| **Reopen Tasks** | Revert completed tasks back to pending |
| **Edit Tasks** | Update task descriptions on the fly |
| **Remove Tasks** | Delete individual tasks by ID with confirmation |
| **Clear Completed** | Bulk-delete all completed tasks at once |
| **Auto-Increment IDs** | Task IDs are unique and never reused |

---

## Demo

```
╔══════════════════════════════════════╗
║      DecodeLabs To-Do Manager        ║
╠══════════════════════════════════════╣
║  1. Add Task(s)                      ║
║  2. View All Tasks                   ║
║  3. View Pending Tasks               ║
║  4. View Completed Tasks             ║
║  5. Mark Task as Complete            ║
║  6. Reopen a Task                    ║
║  7. Edit a Task                      ║
║  8. Remove a Task                    ║
║  9. Clear All Completed Tasks        ║
║  0. Exit                             ║
╚══════════════════════════════════════╝
  Your choice: 1

  [Bulk-Add Mode] Type each task and press Enter.
  Type 'done' when finished.

  Enter task (or 'done'): Review pull requests
  ✓ Task #1 added: 'Review pull requests'
  Enter task (or 'done'): Update documentation
  ✓ Task #2 added: 'Update documentation'
  Enter task (or 'done'): done

  2 task(s) added. Returning to main menu.
```

---

## Installation & Usage

### Prerequisites
- Python 3.7 or higher

### Clone the Repository
```bash
git clone https://github.com/Muqadas-Fareed-devt/decodelabs-todo.git
cd decodelabs-todo
```

### Run the Application
```bash
python todo_list.py
```

---

## Project Structure

```
decodelabs-todo/
├── todo_list.py          # Main application (CLI controller + core logic)
└── README.md             # Project documentation
```

---

## Menu Options

| Option | Action |
|--------|--------|
| `1` | **Add Task(s)** — Enter bulk-add mode to quickly add multiple tasks |
| `2` | **View All Tasks** — Display every task with status icons |
| `3` | **View Pending Tasks** — Filter and show only pending items |
| `4` | **View Completed Tasks** — Filter and show only completed items |
| `5` | **Mark Task as Complete** — Select a task by ID to mark it done |
| `6` | **Reopen a Task** — Revert a completed task back to pending |
| `7` | **Edit a Task** — Change the description of an existing task |
| `8` | **Remove a Task** — Delete a task by ID (with confirmation) |
| `9` | **Clear All Completed Tasks** — Mass-delete all completed tasks |
| `0` | **Exit** — Close the application |

---

## Data Model

Each task is stored as a dictionary with the following structure:

```python
{
    "id": int,        # Auto-incremented unique identifier
    "task": str,      # Task description
    "status": str     # "pending" or "completed"
}
```

> **Note:** Tasks are currently stored in volatile memory (RAM). All data will be lost when the program exits. JSON serialization for persistence is planned for the next iteration.

---

## Roadmap

- [ ] **JSON Persistence** — Save and load tasks from a local JSON file
- [ ] **Priority Levels** — Add `low`, `medium`, `high` priority tags
- [ ] **Due Dates** — Assign deadlines to tasks
- [ ] **Search & Filter** — Search tasks by keyword
- [ ] **Export** — Export task list to CSV or Markdown
- [ ] **Color Themes** — Optional ANSI color support for better UX

---

## Contributing

Contributions are welcome! If you'd like to improve this project:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

This project is open-source and available under the [MIT License](LICENSE).

---

## Author

**Muqadas Fareed** — [@Muqadas-Fareed-devt](https://github.com/Muqadas-Fareed-devt)

Built with Python and a love for clean CLI tools.

---

> *"Stay productive. One task at a time."* 🚀
