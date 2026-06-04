import os

TASKS_FILE = os.getenv("TASKS_FILE_PATH", "tasks.json")
DEFAULT_PRIORITY = "medium"
VALID_PRIORITIES = ("low", "medium", "high")
