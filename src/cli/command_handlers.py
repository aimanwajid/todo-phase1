"""
Command handlers for the CLI interface.
"""
import sys
import os
from typing import List, Optional

# Add the src directory to the Python path
src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from src.models.todo_item import TodoItem
from src.services.todo_service import TodoService
from src.lib.validation import validate_todo_title, validate_item_id
from src.lib.formatting import format_todo_list


class CommandHandlers:
    """Handles CLI commands for the todo application."""
    
    def __init__(self, service: TodoService):
        """
        Initialize command handlers with a TodoService.
        
        Args:
            service: The TodoService to use for operations
        """
        self.service = service
    
    def handle_add(self, args: List[str]) -> str:
        """
        Handle the 'add' command.
        
        Args:
            args: Arguments for the add command (should contain the todo title)
            
        Returns:
            A string response message
        """
        if not args:
            return "Usage: add \"todo description\""
        
        title = " ".join(args)
        if title.startswith('"') and title.endswith('"') and len(title) > 1:
            title = title[1:-1]  # Remove surrounding quotes
        
        try:
            validate_todo_title(title)
        except ValueError as e:
            return f"Error adding todo: {e}"
        
        try:
            new_item = self.service.add_todo(title)
            return f"Added todo: '{new_item.title}' with ID {new_item.id}"
        except ValueError as e:
            return f"Error adding todo: {e}"
    
    def handle_list(self) -> str:
        """
        Handle the 'list' command.

        Returns:
            A string response with the list of todos
        """
        todos = self.service.get_all_todos()
        return format_todo_list(todos)
    
    def handle_view(self) -> str:
        """
        Handle the 'view' command (alias for 'list').
        
        Returns:
            A string response with the list of todos
        """
        return self.handle_list()
    
    def handle_update(self, args: List[str]) -> str:
        """
        Handle the 'update' command.
        
        Args:
            args: Arguments for the update command (should contain ID and new title)
            
        Returns:
            A string response message
        """
        if len(args) < 2:
            return "Usage: update <id> \"new description\""
        
        try:
            item_id = int(args[0])
        except ValueError:
            return "Error: ID must be a number"
        
        new_title = " ".join(args[1:])
        if new_title.startswith('"') and new_title.endswith('"') and len(new_title) > 1:
            new_title = new_title[1:-1]  # Remove surrounding quotes
        
        try:
            validate_item_id(item_id)
            validate_todo_title(new_title)
        except ValueError as e:
            return f"Error: {e}"
        
        try:
            success = self.service.update_todo(item_id, new_title)
            if success:
                return f"Updated todo with ID {item_id}"
            else:
                return f"Error: Todo with ID {item_id} not found"
        except ValueError as e:
            return f"Error: {e}"
    
    def handle_delete(self, args: List[str]) -> str:
        """
        Handle the 'delete' command.
        
        Args:
            args: Arguments for the delete command (should contain ID)
            
        Returns:
            A string response message
        """
        if not args:
            return "Usage: delete <id>"
        
        try:
            item_id = int(args[0])
        except ValueError:
            return "Error: ID must be a number"
        
        try:
            validate_item_id(item_id)
        except ValueError as e:
            return f"Error: {e}"
        
        success = self.service.delete_todo(item_id)
        if success:
            return f"Deleted todo with ID {item_id}"
        else:
            return f"Error: Todo with ID {item_id} not found"
    
    def handle_complete(self, args: List[str]) -> str:
        """
        Handle the 'complete' command.
        
        Args:
            args: Arguments for the complete command (should contain ID)
            
        Returns:
            A string response message
        """
        if not args:
            return "Usage: complete <id>"
        
        try:
            item_id = int(args[0])
        except ValueError:
            return "Error: ID must be a number"
        
        try:
            validate_item_id(item_id)
        except ValueError as e:
            return f"Error: {e}"
        
        success = self.service.mark_complete(item_id)
        if success:
            return f"Marked todo with ID {item_id} as complete"
        else:
            return f"Error: Todo with ID {item_id} not found"
    
    def handle_help(self) -> str:
        """
        Handle the 'help' command.
        
        Returns:
            A string with help information
        """
        help_text = """
Available commands:
  add "todo description"    - Add a new todo
  list                     - List all todos
  view                     - List all todos (alias for list)
  update <id> "new desc"   - Update a todo's description
  delete <id>              - Delete a todo
  complete <id>            - Mark a todo as complete
  exit                     - Exit the application
  help                     - Show this help message

Examples:
  add "Buy groceries"
  list
  update 1 "Buy groceries and cook dinner"
  complete 1
  delete 1
        """
        return help_text.strip()