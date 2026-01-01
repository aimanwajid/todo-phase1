# CLI Interface Contract: Console Todo Application

## Command Structure
The application accepts commands via command-line arguments or interactive input.

## Commands

### Add Todo
- **Command**: `add "todo description"`
- **Input**: Todo description as string
- **Output**: Confirmation message with assigned ID
- **Error Cases**: Empty description

### List Todos
- **Command**: `list` or `view`
- **Input**: None
- **Output**: Formatted list of all todos with IDs and completion status
- **Error Cases**: No todos exist

### Update Todo
- **Command**: `update <id> "new description"`
- **Input**: Todo ID (int) and new description (string)
- **Output**: Confirmation message
- **Error Cases**: Invalid ID, empty description

### Delete Todo
- **Command**: `delete <id>`
- **Input**: Todo ID (int)
- **Output**: Confirmation message
- **Error Cases**: Invalid ID

### Complete Todo
- **Command**: `complete <id>`
- **Input**: Todo ID (int)
- **Output**: Confirmation message
- **Error Cases**: Invalid ID

### Exit Application
- **Command**: `exit` or `quit`
- **Input**: None
- **Output**: Exit message
- **Error Cases**: None