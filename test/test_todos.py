from sqlalchemy import  desc
from ..routers.todo import get_db, get_current_user
from ..main import app
from fastapi import status
from ..models import Todos
from .utils import *

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_read_all_authenticated(test_todo):
    response = client.get("/todos/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'id': 1, 'complete': False, 'title': 'Learn to code', 'description': 'Need to learn', 'priority': 5, 'user_id': 1}]

def test_read_one_authenticated_not_found():
    response = client.get("/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found.'}

def test_get_todo(test_todo):
    response = client.get("/todos/1")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'id': 1, 'complete': False, 'title': 'Learn to code', 'description': 'Need to learn', 'priority': 5, 'user_id': 1}

def test_create_todo(test_todo):
    request_data = {
        'title': 'New todo',
        'description': 'New todo desc',
        'priority': 5,
        'complete': False
    }

    response = client.post("/todos", json=request_data)
    assert response.status_code == status.HTTP_201_CREATED
    
    db = TestingSessionLocal()
    created_todo = db.query(Todos).order_by(desc(Todos.id)).first()
    assert created_todo.title == request_data.get('title')
    assert created_todo.description == request_data.get('description')
    assert created_todo.user_id == 1

def test_update_todo_not_found(test_todo):
    request_data = {
        'title': 'todo title',
        'description': 'New todo desc',
        'priority': 5,
        'complete': False
    }

    response = client.put("/todos/999", json=request_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found.'}

def test_update_todo(test_todo):
    request_data = {
        'title': 'todo title',
        'description': 'New todo desc',
        'priority': 5,
        'complete': False
    }

    response = client.put("/todos/1", json=request_data)
    assert response.status_code == status.HTTP_204_NO_CONTENT
    db = TestingSessionLocal()
    updated_todo = db.query(Todos).filter(Todos.id == 1).first()
    assert updated_todo.title == request_data.get('title')
    assert updated_todo.description == request_data.get('description')
    assert updated_todo.user_id == 1

def test_delete_todo_not_found(test_todo):
    response = client.delete("/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail': 'Todo not found.'}

def test_delete_todo(test_todo):
    response = client.delete("/todos/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    deleted_todo = db.query(Todos).filter(Todos.id == 1).first()
    assert deleted_todo is None
    