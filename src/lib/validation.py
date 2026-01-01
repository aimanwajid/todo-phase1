"""
Validation and error handling utilities for the todo application.
"""


class ValidationError(Exception):
    """Exception raised for validation errors."""
    pass


class TodoError(Exception):
    """Base exception for todo-related errors."""
    pass


class ItemNotFoundError(TodoError):
    """Exception raised when a requested item is not found."""
    pass


def validate_todo_title(title: str) -> None:
    """
    Validate a todo title.
    
    Args:
        title: The title to validate
        
    Raises:
        ValidationError: If the title is invalid
    """
    if not title:
        raise ValidationError("Title cannot be empty")
    
    if not isinstance(title, str):
        raise ValidationError("Title must be a string")
    
    if len(title.strip()) == 0:
        raise ValidationError("Title cannot be empty or just whitespace")


def validate_item_id(item_id: int) -> None:
    """
    Validate a todo item ID.
    
    Args:
        item_id: The ID to validate
        
    Raises:
        ValidationError: If the ID is invalid
    """
    if not isinstance(item_id, int):
        raise ValidationError("Item ID must be an integer")
    
    if item_id <= 0:
        raise ValidationError("Item ID must be a positive integer")


def validate_bool(value: bool) -> None:
    """
    Validate a boolean value.
    
    Args:
        value: The boolean value to validate
        
    Raises:
        ValidationError: If the value is not a boolean
    """
    if not isinstance(value, bool):
        raise ValidationError("Value must be a boolean")