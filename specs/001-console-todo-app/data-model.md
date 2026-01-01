# Data Model: Console Todo Application

## TodoItem Entity

**Attributes:**
- `id`: int (unique identifier for the todo item)
- `title`: str (the task description/title)
- `completed`: bool (indicates whether the task is completed)

**Validation Rules:**
- `id` must be a positive integer
- `title` must not be empty or None
- `completed` must be a boolean value

**State Transitions:**
- `incomplete` → `completed` when marked as complete
- `completed` → `incomplete` when marked as incomplete (if feature is supported)

## TodoList Collection

**Attributes:**
- `items`: list[TodoItem] (collection of all todo items)

**Operations:**
- Add a new TodoItem
- Remove a TodoItem by ID
- Update a TodoItem by ID
- Retrieve all TodoItems
- Retrieve a specific TodoItem by ID
- Mark a TodoItem as completed/incomplete by ID