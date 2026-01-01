# Quickstart Guide: Console Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager (for dependency management, though not used in this project)

## Installation
1. Clone the repository
2. Navigate to the project directory
3. No additional installation steps needed (no external dependencies)

## Running the Application
```bash
python main.py
```

## Basic Usage
Once the application is running, you can use the following commands:

### Adding a Todo
```bash
python main.py add "Buy groceries"
```

### Listing Todos
```bash
python main.py list
```

### Updating a Todo
```bash
python main.py update 1 "Buy groceries and cook dinner"
```

### Completing a Todo
```bash
python main.py complete 1
```

### Deleting a Todo
```bash
python main.py delete 1
```

## Interactive Mode
You can also run the application in interactive mode:
```bash
python main.py
```
Then enter commands when prompted:
- `add "task description"`
- `list`
- `update 1 "new description"`
- `complete 1`
- `delete 1`
- `exit`

## Example Workflow
1. Add a few todos: `python main.py add "Complete project proposal"`
2. View your todos: `python main.py list`
3. Mark a todo as complete: `python main.py complete 1`
4. Update a todo: `python main.py update 1 "Complete and submit project proposal"`
5. Delete a todo when no longer needed: `python main.py delete 2`