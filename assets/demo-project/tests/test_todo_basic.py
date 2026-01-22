#!/usr/bin/env python3
"""
Basic Todo Tests - Demo Project
================================

Initial test suite with intentional gaps to demonstrate
Code Quality Guardian capabilities.
"""

import pytest
import json
from src.todo_api import app
from src.database import Database

@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            # Clear database before each test
            db = Database()
            db.clear_all()
        yield client

@pytest.fixture
def sample_todo():
    """Sample todo data for testing"""
    return {
        'title': 'Test Todo',
        'description': 'This is a test todo',
        'priority': 'medium'
    }

def test_create_todo(client, sample_todo):
    """Test creating a new todo"""
    response = client.post('/todos', 
                         data=json.dumps(sample_todo),
                         content_type='application/json')
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == sample_todo['title']
    assert data['completed'] is False
    assert 'id' in data
    assert 'created_at' in data

def test_get_todos_empty(client):
    """Test getting todos when empty"""
    response = client.get('/todos')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['todos'] == []
    assert data['count'] == 0

def test_get_todos_with_data(client, sample_todo):
    """Test getting todos when data exists"""
    # Create a todo first
    client.post('/todos', 
               data=json.dumps(sample_todo),
               content_type='application/json')
    
    response = client.get('/todos')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data['todos']) == 1
    assert data['count'] == 1

def test_get_todo_by_id(client, sample_todo):
    """Test getting a specific todo"""
    # Create a todo first
    create_response = client.post('/todos', 
                                data=json.dumps(sample_todo),
                                content_type='application/json')
    todo_id = json.loads(create_response.data)['id']
    
    # Get the todo
    response = client.get(f'/todos/{todo_id}')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == todo_id
    assert data['title'] == sample_todo['title']

def test_update_todo(client, sample_todo):
    """Test updating a todo"""
    # Create a todo first
    create_response = client.post('/todos', 
                                data=json.dumps(sample_todo),
                                content_type='application/json')
    todo_id = json.loads(create_response.data)['id']
    
    # Update the todo
    update_data = {'title': 'Updated Todo', 'completed': True}
    response = client.put(f'/todos/{todo_id}',
                         data=json.dumps(update_data),
                         content_type='application/json')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['title'] == 'Updated Todo'
    assert data['completed'] is True

def test_delete_todo(client, sample_todo):
    """Test deleting a todo"""
    # Create a todo first
    create_response = client.post('/todos', 
                                data=json.dumps(sample_todo),
                                content_type='application/json')
    todo_id = json.loads(create_response.data)['id']
    
    # Delete the todo
    response = client.delete(f'/todos/{todo_id}')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'deleted successfully' in data['message']
    
    # Verify it's gone
    get_response = client.get(f'/todos/{todo_id}')
    assert get_response.status_code == 404

def test_get_todo_stats(client, sample_todo):
    """Test getting todo statistics"""
    # Create a few todos
    for i in range(3):
        todo_data = sample_todo.copy()
        todo_data['title'] = f'Test Todo {i}'
        if i == 0:
            todo_data['priority'] = 'high'
        client.post('/todos', 
                   data=json.dumps(todo_data),
                   content_type='application/json')
    
    response = client.get('/todos/stats')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['total_todos'] == 3
    assert data['pending'] == 3
    assert data['completed'] == 0
    assert data['completion_rate'] == 0.0
    assert data['by_priority']['high'] == 1
    assert data['by_priority']['medium'] == 2

def test_invalid_todo_creation(client):
    """Test creating todo with invalid data"""
    # Empty request
    response = client.post('/todos', data='', content_type='application/json')
    assert response.status_code == 400
    
    # Missing title
    response = client.post('/todos', 
                         data=json.dumps({'description': 'No title'}),
                         content_type='application/json')
    assert response.status_code == 400
    
    # Empty title
    response = client.post('/todos', 
                         data=json.dumps({'title': ''}),
                         content_type='application/json')
    assert response.status_code == 400