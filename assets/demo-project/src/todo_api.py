#!/usr/bin/env python3
"""
Todo API - Demo Project
========================

A simple REST API for managing todo items. This project intentionally
contains quality gaps for demonstrating Code Quality Guardian capabilities.
"""

from flask import Flask, request, jsonify
from typing import Dict, List, Optional
import uuid
from datetime import datetime
import logging

from .database import Database, DatabaseError

app = Flask(__name__)
db = Database()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TodoError(Exception):
    """Custom exception for todo operations"""
    pass

class TodoValidationError(TodoError):
    """Validation error for todo data"""
    pass

class TodoNotFoundError(TodoError):
    """Raised when todo is not found"""
    pass

def validate_todo_data(data: Dict) -> None:
    """Validate todo data
    
    Args:
        data: Dictionary containing todo data
        
    Raises:
        TodoValidationError: If validation fails
    """
    if not isinstance(data, dict):
        raise TodoValidationError("Todo data must be a dictionary")
    
    if not data.get('title'):
        raise TodoValidationError("Title is required")
    
    title = data['title']
    if not isinstance(title, str) or len(title.strip()) == 0:
        raise TodoValidationError("Title must be a non-empty string")
    
    if len(title) > 200:
        raise TodoValidationError("Title too long (max 200 characters)")
    
    # Validate priority if provided
    if 'priority' in data:
        priority = data['priority']
        if priority not in ['low', 'medium', 'high']:
            raise TodoValidationError("Priority must be low, medium, or high")

@app.route('/todos', methods=['GET'])
def get_todos():
    """Get all todos
    
    Returns:
        JSON response with all todos
    """
    try:
        todos = db.get_all_todos()
        return jsonify({'todos': todos, 'count': len(todos)})
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return jsonify({'error': 'Failed to retrieve todos'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/todos/<todo_id>', methods=['GET'])
def get_todo(todo_id: str):
    """Get a specific todo by ID
    
    Args:
        todo_id: UUID of the todo
        
    Returns:
        JSON response with the todo or error
    """
    if not todo_id:
        return jsonify({'error': 'Todo ID is required'}), 400
    
    try:
        todo = db.get_todo(todo_id)
        if not todo:
            raise TodoNotFoundError(f"Todo {todo_id} not found")
        return jsonify(todo)
    except TodoNotFoundError as e:
        return jsonify({'error': str(e)}), 404
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return jsonify({'error': 'Failed to retrieve todo'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/todos', methods=['POST'])
def create_todo():
    """Create a new todo
    
    Returns:
        JSON response with created todo or error
    """
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'Request body is required'}), 400
    
    try:
        validate_todo_data(data)
        
        todo = {
            'id': str(uuid.uuid4()),
            'title': data['title'].strip(),
            'description': data.get('description', ''),
            'priority': data.get('priority', 'medium'),
            'completed': False,
            'created_at': datetime.utcnow().isoformat(),
            'updated_at': datetime.utcnow().isoformat()
        }
        
        created_todo = db.create_todo(todo)
        logger.info(f"Created todo: {created_todo['id']}")
        
        return jsonify(created_todo), 201
    except TodoValidationError as e:
        return jsonify({'error': str(e)}), 400
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return jsonify({'error': 'Failed to create todo'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/todos/<todo_id>', methods=['PUT'])
def update_todo(todo_id: str):
    """Update an existing todo
    
    Args:
        todo_id: UUID of the todo to update
        
    Returns:
        JSON response with updated todo or error
    """
    if not todo_id:
        return jsonify({'error': 'Todo ID is required'}), 400
    
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'Request body is required'}), 400
    
    try:
        # Check if todo exists
        existing_todo = db.get_todo(todo_id)
        if not existing_todo:
            raise TodoNotFoundError(f"Todo {todo_id} not found")
        
        # Validate update data
        if 'title' in data:
            validate_todo_data(data)
        
        # Update todo
        update_data = {
            **data,
            'updated_at': datetime.utcnow().isoformat()
        }
        
        updated_todo = db.update_todo(todo_id, update_data)
        logger.info(f"Updated todo: {todo_id}")
        
        return jsonify(updated_todo)
    except TodoNotFoundError as e:
        return jsonify({'error': str(e)}), 404
    except TodoValidationError as e:
        return jsonify({'error': str(e)}), 400
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return jsonify({'error': 'Failed to update todo'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/todos/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id: str):
    """Delete a todo
    
    Args:
        todo_id: UUID of the todo to delete
        
    Returns:
        JSON response confirming deletion or error
    """
    if not todo_id:
        return jsonify({'error': 'Todo ID is required'}), 400
    
    try:
        # Check if todo exists
        existing_todo = db.get_todo(todo_id)
        if not existing_todo:
            raise TodoNotFoundError(f"Todo {todo_id} not found")
        
        db.delete_todo(todo_id)
        logger.info(f"Deleted todo: {todo_id}")
        
        return jsonify({'message': 'Todo deleted successfully'})
    except TodoNotFoundError as e:
        return jsonify({'error': str(e)}), 404
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return jsonify({'error': 'Failed to delete todo'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/todos/bulk', methods=['POST'])
def bulk_create_todos():
    """Create multiple todos at once (REQ-007)
    
    Returns:
        JSON response with created todos or error
    """
    data = request.get_json()
    
    if not data or 'todos' not in data:
        return jsonify({'error': 'Request body with todos array is required'}), 400
    
    todos = data['todos']
    
    if not isinstance(todos, list):
        return jsonify({'error': 'Todos must be an array'}), 400
    
    if len(todos) > 100:
        return jsonify({'error': 'Cannot create more than 100 todos at once'}), 400
    
    created_todos = []
    errors = []
    
    try:
        for i, todo_data in enumerate(todos):
            try:
                validate_todo_data(todo_data)
                
                todo = {
                    'id': str(uuid.uuid4()),
                    'title': todo_data['title'].strip(),
                    'description': todo_data.get('description', ''),
                    'priority': todo_data.get('priority', 'medium'),
                    'completed': False,
                    'created_at': datetime.utcnow().isoformat(),
                    'updated_at': datetime.utcnow().isoformat()
                }
                
                created_todo = db.create_todo(todo)
                created_todos.append(created_todo)
                
            except (TodoValidationError, DatabaseError) as e:
                errors.append({'index': i, 'error': str(e)})
        
        logger.info(f"Bulk created {len(created_todos)} todos")
        
        return jsonify({
            'created_todos': created_todos,
            'count': len(created_todos),
            'errors': errors
        }), 201
        
    except DatabaseError as e:
        logger.error(f"Database error in bulk operation: {e}")
        return jsonify({'error': 'Failed to complete bulk operation'}), 500
    except Exception as e:
        logger.error(f"Unexpected error in bulk operation: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/todos/stats', methods=['GET'])
def get_todo_stats():
    """Get statistics about todos
    
    Returns:
        JSON response with todo statistics
    """
    try:
        todos = db.get_all_todos()
        total = len(todos)
        completed = len([t for t in todos if t.get('completed', False)])
        pending = total - completed
        
        # Priority breakdown
        high_priority = len([t for t in todos if t.get('priority') == 'high'])
        medium_priority = len([t for t in todos if t.get('priority') == 'medium'])
        low_priority = len([t for t in todos if t.get('priority') == 'low'])
        
        stats = {
            'total_todos': total,
            'completed': completed,
            'pending': pending,
            'completion_rate': round((completed / total * 100) if total > 0 else 0, 2),
            'by_priority': {
                'high': high_priority,
                'medium': medium_priority,
                'low': low_priority
            }
        }
        
        return jsonify(stats)
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return jsonify({'error': 'Failed to retrieve statistics'}), 500
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)