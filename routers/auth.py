from datetime import timedelta
from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Request
from ..dependencies import get_db
from ..schemas.user import CreateUserRequest
from ..schemas.token import Token
from ..services.user_service import authenticate_user, create_access_token, create_user

from starlette import status
from fastapi.security import OAuth2PasswordRequestForm

from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles


router = APIRouter(
    prefix='/auth',
    tags=['auth']
)

db_depencency = Annotated[Session, Depends(get_db)]

templates = Jinja2Templates(directory="TodoApp/templates")

router.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")

### Pages ###

@router.get("/login-page")
def render_login_page(request: Request):
    return templates.TemplateResponse(request, "auth/login.html")

@router.get("/register-page")
def render_register_page(request: Request):
    return templates.TemplateResponse(request, "auth/register.html")

### Endpoints ###

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_depencency, 
                      create_user_request: CreateUserRequest):
    return create_user(db, create_user_request)

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
                                 db: db_depencency):
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail='Could not validate user.')
    token = create_access_token(user.username, user.id, user.role, timedelta(minutes=20))
    
    return {'access_token': token, 'token_type': 'bearer'}
    
