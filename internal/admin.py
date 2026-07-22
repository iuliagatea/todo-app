from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Path, Depends
from ..models.todo import Todo
from ..dependencies import get_db
from starlette import status
from ..services.user_service import get_current_user

router = APIRouter(
    prefix='/admin',
    tags=['admin']
)

db_depencency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/todos", status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency, db: db_depencency):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    return db.query(Todo).all()
    
@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency,
                      db: db_depencency, 
                      todo_id: int = Path(gt=0)):
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    todo_model = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if todo_model is None:
        raise HTTPException(status_code=404, detail= 'Todo not found.')
    
    db.delete(todo_model)
    db.commit()