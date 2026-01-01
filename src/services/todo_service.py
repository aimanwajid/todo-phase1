"""
TodoService providing business logic for todo operations.
"""
from typing import List, Optional
from ..models.todo_item import TodoItem
from ..models.todo_list import TodoList


class TodoService:
    """
    Service class that handles business logic for todo operations,
    managing the TodoList and providing methods for all required operations.
    """
    
    def __init__(self):
        """Initialize the TodoService with an empty TodoList."""
        self._todo_list = TodoList()
    
    @property
    def todo_list(self) -> TodoList:
        """Get the TodoList managed by this service."""
        return self._todo_list
    
    def add_todo(self, title: str) -> TodoItem:
        """
        Add a new todo item to the list.
        
        Args:
            title: The title/description of the new todo item
            
        Returns:
            The newly created TodoItem with a unique ID
        """
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string")
        
        return self._todo_list.add_item(title)
    
    def get_all_todos(self) -> List[TodoItem]:
        """
        Get all todo items.
        
        Returns:
            A list of all TodoItems in the collection
        """
        return self._todo_list.get_all_items()
    
    def get_todo_by_id(self, item_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item by ID.
        
        Args:
            item_id: The ID of the item to retrieve
            
        Returns:
            The TodoItem if found, None otherwise
        """
        return self._todo_list.get_item_by_id(item_id)
    
    def update_todo(self, item_id: int, new_title: str) -> bool:
        """
        Update a todo item's title by ID.
        
        Args:
            item_id: The ID of the item to update
            new_title: The new title for the item
            
        Returns:
            True if the item was found and updated, False otherwise
        """
        if not new_title or not isinstance(new_title, str):
            raise ValueError("New title must be a non-empty string")
        
        return self._todo_list.update_item(item_id, new_title)
    
    def delete_todo(self, item_id: int) -> bool:
        """
        Delete a todo item by ID.
        
        Args:
            item_id: The ID of the item to delete
            
        Returns:
            True if the item was found and deleted, False otherwise
        """
        return self._todo_list.remove_item(item_id)
    
    def mark_complete(self, item_id: int) -> bool:
        """
        Mark a todo item as complete by ID.
        
        Args:
            item_id: The ID of the item to mark as complete
            
        Returns:
            True if the item was found and marked complete, False otherwise
        """
        return self._todo_list.mark_complete(item_id)
    
    def mark_incomplete(self, item_id: int) -> bool:
        """
        Mark a todo item as incomplete by ID.
        
        Args:
            item_id: The ID of the item to mark as incomplete
            
        Returns:
            True if the item was found and marked incomplete, False otherwise
        """
        return self._todo_list.mark_incomplete(item_id)
    
    def get_next_id(self) -> int:
        """
        Get the next available ID for a new item.
        
        Returns:
            The next ID that will be assigned to a new item
        """
        return self._todo_list.get_next_id()