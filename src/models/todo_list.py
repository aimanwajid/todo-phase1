"""
TodoList model representing the collection of all TodoItems in memory.
"""
from typing import List, Optional
from .todo_item import TodoItem


class TodoList:
    """
    Represents the collection of all TodoItems in memory, providing methods 
    to add, remove, update, and retrieve items.
    """
    
    def __init__(self):
        """Initialize an empty TodoList."""
        self._items: List[TodoItem] = []
        self._next_id = 1
    
    def add_item(self, title: str) -> TodoItem:
        """
        Add a new TodoItem to the list.
        
        Args:
            title: The title/description of the new todo item
            
        Returns:
            The newly created TodoItem with a unique ID
        """
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string")
        
        new_item = TodoItem(id=self._next_id, title=title, completed=False)
        self._items.append(new_item)
        self._next_id += 1
        return new_item
    
    def remove_item(self, item_id: int) -> bool:
        """
        Remove a TodoItem by ID.
        
        Args:
            item_id: The ID of the item to remove
            
        Returns:
            True if the item was found and removed, False otherwise
        """
        for i, item in enumerate(self._items):
            if item.id == item_id:
                del self._items[i]
                return True
        return False
    
    def update_item(self, item_id: int, new_title: str) -> bool:
        """
        Update a TodoItem by ID.
        
        Args:
            item_id: The ID of the item to update
            new_title: The new title for the item
            
        Returns:
            True if the item was found and updated, False otherwise
        """
        if not new_title or not isinstance(new_title, str):
            raise ValueError("New title must be a non-empty string")
        
        for item in self._items:
            if item.id == item_id:
                item.title = new_title
                return True
        return False
    
    def get_all_items(self) -> List[TodoItem]:
        """
        Retrieve all TodoItems.
        
        Returns:
            A list of all TodoItems in the collection
        """
        return self._items.copy()
    
    def get_item_by_id(self, item_id: int) -> Optional[TodoItem]:
        """
        Retrieve a specific TodoItem by ID.
        
        Args:
            item_id: The ID of the item to retrieve
            
        Returns:
            The TodoItem if found, None otherwise
        """
        for item in self._items:
            if item.id == item_id:
                return item
        return None
    
    def mark_complete(self, item_id: int) -> bool:
        """
        Mark a TodoItem as completed by ID.
        
        Args:
            item_id: The ID of the item to mark as complete
            
        Returns:
            True if the item was found and marked complete, False otherwise
        """
        item = self.get_item_by_id(item_id)
        if item:
            item.completed = True
            return True
        return False
    
    def mark_incomplete(self, item_id: int) -> bool:
        """
        Mark a TodoItem as incomplete by ID.
        
        Args:
            item_id: The ID of the item to mark as incomplete
            
        Returns:
            True if the item was found and marked incomplete, False otherwise
        """
        item = self.get_item_by_id(item_id)
        if item:
            item.completed = False
            return True
        return False
    
    def get_next_id(self) -> int:
        """
        Get the next available ID for a new item.
        
        Returns:
            The next ID that will be assigned to a new item
        """
        return self._next_id
    
    def __len__(self) -> int:
        """Return the number of items in the list."""
        return len(self._items)
    
    def __iter__(self):
        """Allow iteration over the items in the list."""
        return iter(self._items)
    
    def __repr__(self) -> str:
        """Return a detailed string representation of the TodoList."""
        return f"TodoList({len(self._items)} items)"