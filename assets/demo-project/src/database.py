#!/usr/bin/env python3
"""
Database Module - Demo Project
================================

Simple in-memory database for the Todo API. This module intentionally
lacks some error handling to demonstrate quality gaps.
"""

from typing import Dict, List, Optional, Any
import threading
from datetime import datetime

class DatabaseError(Exception):
    """Base exception for database operations"""
    pass

class DatabaseConnectionError(DatabaseError):
    """Exception for connection-related errors"""
    pass

class Database:
    """Simple in-memory database implementation"""
    
    def __init__(self):
        self._todos: Dict[str, Dict] = {}
        self._lock = threading.RLock()
        self._connected = True
    
    def _check_connection(self):
        """Check if database connection is active"""
        if not self._connected:
            raise DatabaseConnectionError("Database connection lost")
    
    def get_todo(self, todo_id: str) -> Optional[Dict]:
        """Get a todo by ID"""
        self._check_connection()
        
        with self._lock:
            return self._todos.get(todo_id)
    
    def get_all_todos(self) -> List[Dict]:
        """Get all todos"""
        self._check_connection()
        
        with self._lock:
            return list(self._todos.values())
    
    def create_todo(self, todo: Dict) -> Dict:
        """Create a new todo"""
        self._check_connection()
        
        with self._lock:
            if not todo.get('id'):
                raise DatabaseError("Todo must have an ID")
            
            self._todos[todo['id']] = todo.copy()
            return self._todos[todo['id']]
    
    def update_todo(self, todo_id: str, updates: Dict) -> Optional[Dict]:
        """Update an existing todo"""
        self._check_connection()
        
        with self._lock:
            if todo_id not in self._todos:
                return None
            
            self._todos[todo_id].update(updates)
            return self._todos[todo_id]
    
    def delete_todo(self, todo_id: str) -> bool:
        """Delete a todo"""
        self._check_connection()
        
        with self._lock:
            if todo_id in self._todos:
                del self._todos[todo_id]
                return True
            return False
    
    def clear_all(self):
        """Clear all todos (for testing)"""
        with self._lock:
            self._todos.clear()
    
    def get_count(self) -> int:
        """Get total number of todos"""
        self._check_connection()
        
        with self._lock:
            return len(self._todos)
    
    def disconnect(self):
        """Simulate database disconnection"""
        self._connected = False
    
    def reconnect(self):
        """Simulate database reconnection"""
        self._connected = True