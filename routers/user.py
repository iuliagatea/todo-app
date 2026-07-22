from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Query
from TodoApp.dependencies import get_db
from TodoApp.models.user import User
from ..schemas.user import UserVerification
from starlette import status
from ..services.user_service import get_current_user, check_password, encrypt_password

router = APIRouter(
    prefix='/users',
    tags=['users']
)

db_depencency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_depencency):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    user_model = db.query(User).filter(User.id == user.get('id')).first()
    
    if user_model is not None:
        return user_model
    
    raise HTTPException(status_code=404, detail= 'Todo not found.')

@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_depencency, user_verification: UserVerification):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    user_model = db.query(User).filter(User.id == user.get('id')).first()

    if not check_password(user_verification.password, user_model.hashed_password):
         raise HTTPException(status_code=401, detail='Error on password change')
    
    user_model.hashed_password = encrypt_password(user_verification.new_password)

    db.add(user_model)
    db.commit()

@router.put("/phone_number", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_depencency, phone_number: str = Query()):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    
    user_model = db.query(User).filter(User.id == user.get('id')).first()

    user_model.phone_number = phone_number

    db.add(user_model)
    db.commit()