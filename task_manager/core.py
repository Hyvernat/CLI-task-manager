import json
import os
from task_manager.config import TASKS_FILE, VALID_PRIORITIES
from task_manager.logger import setup_logger

logger = setup_logger()


def load_tasks() -> list[dict]:
    """Load tasks from the JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks: list[dict]) -> None:
    """Save tasks to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description: str, priority: str = "medium") -> dict:
    """Add a new task and return it."""
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"Invalid priority '{priority}'. Choose from: {VALID_PRIORITIES}")

    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": task_id, "description": description, "priority": priority, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    logger.info("Task added: [%d] %s (priority=%s)", task_id, description, priority)
    return task


def list_tasks() -> list[dict]:
    """Return all tasks."""
    tasks = load_tasks()
    logger.info("Listed %d tasks", len(tasks))
    return tasks


def delete_task(task_id: int) -> bool:
    """Delete a task by ID. Returns True if deleted, False if not found."""
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        logger.warning("Task %d not found", task_id)
        return False
    save_tasks(new_tasks)
    logger.info("Task %d deleted", task_id)
    return True
