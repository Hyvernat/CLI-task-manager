# CLI Task Manager

A command-line task manager with subcommands, logging, environment variables, and unit tests.

## Setup

```bash
git clone https://github.com/Hyvernat/CLI-task-manager.git
cd CLI-task-manager
pip install -r requirements.txt
```

## Usage

```bash
# Add a task
python -m task_manager.cli add "Fix the bug" --priority high

# List all tasks
python -m task_manager.cli list

# Delete a task by ID
python -m task_manager.cli delete 1
```

## Environment Variable

Override the tasks file location:
```bash
TASKS_FILE_PATH=/tmp/my_tasks.json python -m task_manager.cli list
```

## Logs

All actions are logged to `logs/task_manager.log`.

## Tests

```bash
pytest tests/ -v
```

## Project Structure

```
CLI-task-manager/
├── task_manager/
│   ├── cli.py       # CLI entry point (argparse subcommands)
│   ├── core.py      # Business logic (add, list, delete)
│   ├── logger.py    # Logging setup
│   └── config.py    # Configuration (env vars)
├── tests/
│   └── test_core.py
├── tasks.json
├── requirements.txt
└── README.md
```
