"""
TodoItem model representing a single task with properties including ID, title, and completion status.
"""
from typing import Optional


class TodoItem:
    """
    Represents a single task with properties including ID (for identification), 
    title/description (the task content), and completion status (boolean indicating 
    if the task is complete).
    """
    
    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Initialize a TodoItem instance.
        
        Args:
            id: Unique identifier for the todo item (positive integer)
            title: The task description/title (non-empty string)
            completed: Boolean indicating if the task is complete (default: False)
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID must be a positive integer")
        
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string")
        
        if not isinstance(completed, bool):
            raise ValueError("Completed must be a boolean value")
        
        self._id = id
        self._title = title
        self._completed = completed
    
    @property
    def id(self) -> int:
        """Get the unique identifier of the todo item."""
        return self._id
    
    @property
    def title(self) -> str:
        """Get the title/description of the todo item."""
        return self._title
    
    @title.setter
    def title(self, value: str) -> None:
        """Set the title/description of the todo item."""
        if not value or not isinstance(value, str):
            raise ValueError("Title must be a non-empty string")
        self._title = value
    
    @property
    def completed(self) -> bool:
        """Get the completion status of the todo item."""
        return self._completed
    
    @completed.setter
    def completed(self, value: bool) -> None:
        """Set the completion status of the todo item."""
        if not isinstance(value, bool):
            raise ValueError("Completed must be a boolean value")
        self._completed = value
    
    def __str__(self) -> str:
        """Return a string representation of the todo item."""
        status = "✓" if self._completed else "○"
        return f"[{status}] {self._id}: {self._title}"
    
    def __repr__(self) -> str:
        """Return a detailed string representation of the todo item."""
        return f"TodoItem(id={self._id}, title='{self._title}', completed={self._completed})"
    
    def __eq__(self, other) -> bool:
        """Check equality with another TodoItem."""
        if not isinstance(other, TodoItem):
            return False
        return (self._id == other._id and 
                self._title == other._title and 
                self._completed == other._completed)