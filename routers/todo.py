from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Path, Depends, Request
from ..models.todo import Todo
from ..schemas.todo import TodoRequest
from starlette import status
from ..dependencies import get_db
from ..services.user_service import get_current_user
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from ..services.redirect import redirect_to_login

router = APIRouter(
    prefix='/todos',
    tags=['todos']
)

db_depencency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

templates = Jinja2Templates(directory="TodoApp/templates")

router.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")

### Pages ###

@router.get("/all")
async def render_todos(request: Request, db: db_depencency):
    try:
        user = await get_current_user(request.cookies.get('access_token'))

        if user is None:
            return redirect_to_login()

        todos = db.query(Todo).filter(Todo.user_id == user.get("id")).all()

        return templates.TemplateResponse(request, "todo/todo.html", {"todos": todos, "user": user})

    except:
        return redirect_to_login()
    

@router.get('/add')
async def render_add_todo_page(request: Request):
    try:
        user = await get_current_user(request.cookies.get('access_token'))

        if user is None:
            return redirect_to_login()

        return templates.TemplateResponse(request, "todo/add-todo.html", {"user": user})

    except:
        return redirect_to_login()


@router.get("/edit/{todo_id}")
async def render_edit_todo_page(request: Request, db: db_depencency, todo_id: int):
    try:
        user = await get_current_user(request.cookies.get('access_token'))

        if user is None:
            return redirect_to_login()

        todo = db.query(Todo).filter(Todo.id == todo_id).first()

        return templates.TemplateResponse(request, "todo/edit-todo.html", {"todo": todo, "user": user})

    except:
        return redirect_to_login()

### Endpoints ###

@router.get("/", status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency, db: db_depencency):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    return db.query(Todo).filter(Todo.user_id == user.get('id')).all()

@router.get("/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo(user: user_dependency, db: db_depencency, todo_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    todo_model = db.query(Todo).filter(Todo.id == todo_id)\
        .filter(Todo.user_id == user.get('id')).first()
    
    if todo_model is not None:
        return todo_model
    
    raise HTTPException(status_code=404, detail= 'Todo not found.')

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency,
                      db: db_depencency, 
                      todo_request: TodoRequest):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    new_todo = Todo(**todo_request.model_dump(), user_id=user.get('id'))
   
    db.add(new_todo)
    db.commit()

@router.put("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user: user_dependency,
                      db: db_depencency, 
                      updated_todo: TodoRequest, 
                      todo_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    todo_model = db.query(Todo).filter(Todo.id == todo_id)\
        .filter(Todo.user_id == user.get('id')).first()
    
    if todo_model is None:
        raise HTTPException(status_code=404, detail= 'Todo not found.')
    
    todo_model.title = updated_todo.title
    todo_model.description = updated_todo.description
    todo_model.priority = updated_todo.priority
    todo_model.complete = updated_todo.complete

    db.add(todo_model)
    db.commit()

@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency,
                      db: db_depencency, 
                      todo_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    todo_model = db.query(Todo).filter(Todo.id == todo_id)\
        .filter(Todo.user_id == user.get('id')).first()
    
    if todo_model is None:
        raise HTTPException(status_code=404, detail= 'Todo not found.')
    
    db.delete(todo_model)
    db.commit()
