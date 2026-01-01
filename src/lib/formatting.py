"""
Formatting utilities for the todo application.
"""
import sys
import os
from typing import List

# Add the src directory to the Python path
src_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from src.models.todo_item import TodoItem


def format_todo_list(todos: List[TodoItem]) -> str:
    """
    Format a list of TodoItems for display.
    
    Args:
        todos: List of TodoItems to format
        
    Returns:
        A formatted string representation of the todo list
    """
    if not todos:
        return "No todos in the list."
    
    result = ["Your todos:"]
    for item in todos:
        status = "✓" if item.completed else "○"
        result.append(f"  {status} [{item.id}] {item.title}")
    
    return "\n".join(result)


def format_single_todo(todo: TodoItem) -> str:
    """
    Format a single TodoItem for display.
    
    Args:
        todo: The TodoItem to format
        
    Returns:
        A formatted string representation of the todo item
    """
    status = "✓" if todo.completed else "○"
    return f"  {status} [{todo.id}] {todo.title}"