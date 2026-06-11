# NOTE: my_tasks is stored in volatile memory (RAM).
# All data will be lost when the program exits.
# Next step: serialize to JSON for persistence.

# --------------------------------------------------------------------------- #
#  DecodeLabs — CLI To-Do List                                                 #
#  Features: add (bulk), view (filtered), remove, edit, complete/reopen        #
# --------------------------------------------------------------------------- #

my_tasks = []
_next_id = 1          # True auto-increment counter; never decremented on delete


# ─────────────────────────────  HELPERS  ──────────────────────────────────── #

def find_task_by_id(task_id):
    """Return the task dict matching task_id, or None if not found."""
    for task in my_tasks:
        if task["id"] == task_id:
            return task
    return None


def _status_icon(status):
    """Return a visual indicator for task status."""
    return "✓" if status == "completed" else "○"


# ─────────────────────────────  CORE FUNCTIONS  ───────────────────────────── #

def add_task(task_name):
    """INSERT: append a new task dict with auto-incremented ID."""
    global _next_id
    my_tasks.append({
        "id":     _next_id,
        "task":   task_name,
        "status": "pending"
    })
    print(f"  ✓ Task #{_next_id} added: '{task_name}'")
    _next_id += 1


def add_tasks_bulk():
    """
    Bulk-add mode: keep prompting for tasks until the user types 'done'.
    Returns to main menu only after the user explicitly exits this loop.
    """
    print("\n  [Bulk-Add Mode] Type each task and press Enter.")
    print("  Type 'done' when finished.\n")
    count = 0
    while True:
        raw = input("  Enter task (or 'done'): ").strip()
        if raw.lower() == "done":
            break
        if raw == "":
            print("  ⚠  Task cannot be empty. Try again or type 'done' to exit.")
            continue
        add_task(raw)
        count += 1
    print(f"\n  {count} task(s) added. Returning to main menu.")


def view_tasks(filter_by="all"):
    """
    SELECT with optional filter.
    filter_by: 'all' | 'pending' | 'completed'
    """
    if not my_tasks:
        print("\n  No tasks found. Start adding some!")
        return

    filtered = (
        my_tasks if filter_by == "all"
        else [t for t in my_tasks if t["status"] == filter_by]
    )

    if not filtered:
        print(f"\n  No {filter_by} tasks found.")
        return

    label = f"All Tasks" if filter_by == "all" else f"{filter_by.capitalize()} Tasks"
    print(f"\n  ── {label} {'─' * (30 - len(label))}")
    for _, task in enumerate(filtered, start=1):
        icon = _status_icon(task["status"])
        print(f"  [{task['id']:>3}]  {icon}  {task['task']}")
    print(f"  {'─' * 36}")
    print(f"  Total shown: {len(filtered)}\n")


def remove_task(task_id):
    """DELETE: remove a task by ID."""
    task = find_task_by_id(task_id)
    if task is None:
        print(f"  ⚠  No task found with ID #{task_id}.")
        return
    my_tasks.remove(task)
    print(f"  ✓ Task #{task_id} ('{task['task']}') removed.")


def edit_task(task_id, new_name):
    """UPDATE task description by ID."""
    task = find_task_by_id(task_id)
    if task is None:
        print(f"  ⚠  No task found with ID #{task_id}.")
        return
    old_name = task["task"]
    task["task"] = new_name
    print(f"  ✓ Task #{task_id} updated: '{old_name}' → '{new_name}'")


def mark_complete(task_id):
    """UPDATE status to 'completed' by ID."""
    task = find_task_by_id(task_id)
    if task is None:
        print(f"  ⚠  No task found with ID #{task_id}.")
        return
    if task["status"] == "completed":
        print(f"  ℹ  Task #{task_id} is already completed.")
        return
    task["status"] = "completed"
    print(f"  ✓ Task #{task_id} marked as completed.")


def reopen_task(task_id):
    """UPDATE status back to 'pending' by ID."""
    task = find_task_by_id(task_id)
    if task is None:
        print(f"  ⚠  No task found with ID #{task_id}.")
        return
    if task["status"] == "pending":
        print(f"  ℹ  Task #{task_id} is already pending.")
        return
    task["status"] = "pending"
    print(f"  ✓ Task #{task_id} reopened (set back to pending).")


def clear_completed():
    """DELETE all completed tasks at once."""
    before = len(my_tasks)
    # Rebuild the list keeping only pending tasks
    my_tasks[:] = [t for t in my_tasks if t["status"] != "completed"]
    removed = before - len(my_tasks)
    if removed == 0:
        print("  ℹ  No completed tasks to clear.")
    else:
        print(f"  ✓ {removed} completed task(s) cleared.")


# ─────────────────────────────  INPUT HELPERS  ────────────────────────────── #

def _get_id(prompt):
    """Prompt for an integer ID; return None on invalid input."""
    raw = input(prompt).strip()
    if raw.isdigit():
        return int(raw)
    print("  ⚠  Invalid ID. Please enter a number.")
    return None


# ─────────────────────────────  MAIN CONTROLLER  ──────────────────────────── #

MENU = """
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
╚══════════════════════════════════════╝"""


def main():
    """Controller: drives the menu loop and delegates to feature functions."""
    print("\n  Welcome to DecodeLabs To-Do List!")

    while True:
        print(MENU)
        choice = input("  Your choice: ").strip()

        if choice == "1":
            add_tasks_bulk()

        elif choice == "2":
            view_tasks("all")

        elif choice == "3":
            view_tasks("pending")

        elif choice == "4":
            view_tasks("completed")

        elif choice == "5":
            view_tasks("all")
            task_id = _get_id("  Enter Task ID to mark complete: ")
            if task_id is not None:
                mark_complete(task_id)

        elif choice == "6":
            view_tasks("completed")
            task_id = _get_id("  Enter Task ID to reopen: ")
            if task_id is not None:
                reopen_task(task_id)

        elif choice == "7":
            view_tasks("all")
            task_id = _get_id("  Enter Task ID to edit: ")
            if task_id is not None:
                new_name = input("  Enter new task description: ").strip()
                if new_name:
                    edit_task(task_id, new_name)
                else:
                    print("  ⚠  Description cannot be empty. Edit cancelled.")

        elif choice == "8":
            view_tasks("all")
            task_id = _get_id("  Enter Task ID to remove: ")
            if task_id is not None:
                confirm = input(f"  Remove task #{task_id}? (y/n): ").strip().lower()
                if confirm == "y":
                    remove_task(task_id)
                else:
                    print("  Remove cancelled.")

        elif choice == "9":
            confirm = input("  Clear ALL completed tasks? (y/n): ").strip().lower()
            if confirm == "y":
                clear_completed()
            else:
                print("  Clear cancelled.")

        elif choice == "0":
            print("\n  Goodbye! Stay productive. 👋\n")
            break

        else:
            print("  ⚠  Invalid choice. Please enter a number from the menu.")


if __name__ == "__main__":
    main()